# See utils/checkpackagelib/readme.txt before editing this file.

import os
import re

from checkpackagelib.base import _CheckFunction
from checkpackagelib.lib import ConsecutiveEmptyLines  # noqa: F401
from checkpackagelib.lib import EmptyLastLine          # noqa: F401
from checkpackagelib.lib import NewlineAtEof           # noqa: F401
from checkpackagelib.lib import TrailingSpace          # noqa: F401
from checkpackagelib.lib import Utf8Characters         # noqa: F401
from checkpackagelib.tool import NotExecutable         # noqa: F401

# used in more than one check
STRING_OR_COMMENT = re.compile(r"(\"[^\"]*\"|'[^']*')|(#|//).*")


def strip_comment(text):
    return STRING_OR_COMMENT.sub(lambda m: m.group(1) or "", text).strip()


def strip_comment_and_strings(text):
    return STRING_OR_COMMENT.sub(lambda m: '""' if m.group(1) else "", text).strip()


class _Structure(_CheckFunction):
    """Keeps track of the curly brackets, to know where each line is located"""
    BRACKET = re.compile(r"[{}]")
    LIST = re.compile(r"=\s*$")

    def before(self):
        # One entry per open curly bracket: the words of the node's name, or
        # None for a list, e.g. 'files = {'
        self.stack = []

    def track(self, code):
        """Update the stack, return the list of entries that were closed"""
        closed = []
        start = 0
        for m in self.BRACKET.finditer(code):
            if m.group() == "{":
                name = code[start:m.start()]
                self.stack.append(None if self.LIST.search(name) else name.split())
            elif self.stack:
                closed.append(self.stack.pop())
            start = m.end()
        return closed


class CommentUnits(_CheckFunction):
    COMMENT = re.compile(r"(?:\"[^\"]*\"|'[^']*'|[^\"'#])*?(?:#|//)(.*)")
    UNIT = re.compile(r"\b\d+ ?([kmg]i?b?)\b", re.IGNORECASE)
    ALLOWED = ["GiB", "MiB", "KiB"]

    def check_line(self, lineno, text):
        comment = self.COMMENT.match(text)
        if not comment:
            return
        for unit in self.UNIT.findall(comment.group(1)):
            if unit not in self.ALLOWED:
                return ["{}:{}: use GiB, MiB or KiB in comments ({}#writing-genimage-cfg)"
                        .format(self.filename, lineno, self.url_to_manual),
                        text]


class CurlyBrackets(_Structure):
    def check_line(self, lineno, text):
        code = strip_comment_and_strings(text)
        in_list = bool(self.stack) and self.stack[-1] is None
        closed = self.track(code)

        if code.startswith("{"):
            return ["{}:{}: open curly bracket must be on the same line as the name ({}#writing-genimage-cfg)"
                    .format(self.filename, lineno, self.url_to_manual),
                    text]
        # lists can be on a single line
        if any(entry is not None for entry in closed) and code != "}":
            return ["{}:{}: closing curly bracket must be alone on its line ({}#writing-genimage-cfg)"
                    .format(self.filename, lineno, self.url_to_manual),
                    text]
        opens_node = "{" in code and not in_list and "=" not in code.split("{")[0]
        if opens_node and not code.endswith("{"):
            return ["{}:{}: node content must start on a new line ({}#writing-genimage-cfg)"
                    .format(self.filename, lineno, self.url_to_manual),
                    text]


class EmptyLineAfterNode(_Structure):
    def before(self):
        super().before()
        self.after_node = False

    def check_line(self, lineno, text):
        code = strip_comment_and_strings(text)
        missing = self.after_node and text.strip() != "" and not code.startswith("}")
        closed = self.track(code)
        self.after_node = bool(closed) and closed[-1] is not None

        if missing:
            return ["{}:{}: missing empty line after the previous node ({}#writing-genimage-cfg)"
                    .format(self.filename, lineno, self.url_to_manual),
                    text]


class Filename(_CheckFunction):
    def before(self):
        if not os.path.basename(self.filename).startswith("genimage"):
            return ["{}:0: filename must begin with genimage ({}#writing-genimage-cfg)"
                    .format(self.filename, self.url_to_manual)]


class GptPartitionTypeUuid(_Structure):
    """Checks that each partition of a GPT image has a partition-type-uuid"""
    OPTION = re.compile(r"^([a-z-]+)\s*=\s*[\"']?([^\"'\s]*)")
    FALSE = ["false", "no", "off"]

    def before(self):
        super().before()
        self.gpt = False
        self.partition = None
        self.missing = []

    def check_line(self, lineno, text):
        code = strip_comment_and_strings(text)
        closed = self.track(code)
        node = self.stack[-1][0] if self.stack and self.stack[-1] else None

        if closed:
            for entry in closed:
                if not entry:
                    continue
                if entry[0] == "partition" and self.partition:
                    if self.partition["needs-type"]:
                        self.missing.append(self.partition)
                    self.partition = None
                elif entry[0] == "image":
                    gpt, missing = self.gpt, self.missing
                    self.gpt, self.missing = False, []
                    if gpt and missing:
                        return ["{}:{}: GPT partition without partition-type-uuid: {} ({}#writing-genimage-cfg)"
                                .format(self.filename, missing[0]["lineno"],
                                        ", ".join(p["name"] for p in missing),
                                        self.url_to_manual),
                                missing[0]["text"]]
            return

        if node == "partition" and code.endswith("{"):
            self.partition = {"name": " ".join(strip_comment(text).rstrip("{").split()[1:]),
                              "lineno": lineno, "text": text, "needs-type": True}
            return

        option = self.OPTION.search(strip_comment(text))
        if not option:
            return
        name, value = option.groups()
        if node == "hdimage":
            # 'gpt = true' is the deprecated form
            if name == "partition-table-type":
                self.gpt = value in ["gpt", "hybrid"]
            elif name == "gpt":
                self.gpt = value.lower() not in self.FALSE
        elif node == "partition" and self.partition:
            if name == "partition-type-uuid":
                self.partition["needs-type"] = False
            elif name == "in-partition-table" and value.lower() in self.FALSE:
                self.partition["needs-type"] = False


class Indent(_Structure):
    def check_line(self, lineno, text):
        if text.strip() == "":
            return
        code = strip_comment_and_strings(text)
        expected = len(self.stack)
        if code.startswith("}"):
            expected = max(0, expected - 1)
        self.track(code)

        if text[:len(text) - len(text.lstrip())] != "\t" * expected:
            return ["{}:{}: should be indented with {} tab(s) ({}#writing-genimage-cfg)"
                    .format(self.filename, lineno, expected, self.url_to_manual),
                    text]


class OptionAssignment(_CheckFunction):
    ASSIGNMENT = re.compile(r"^[\w-]+(\s*)\+?=(\s*)(.*)$")

    def check_line(self, lineno, text):
        m = self.ASSIGNMENT.search(strip_comment(text))
        if not m:
            return
        space_before, space_after, value = m.groups()
        if space_before != " " or (value and space_after != " "):
            return ["{}:{}: use one space before and after '=' ({}#writing-genimage-cfg)"
                    .format(self.filename, lineno, self.url_to_manual),
                    text]


class SizeNotation(_CheckFunction):
    OPTION = re.compile(r"^(?:offset|size)\s*=\s*[\"']?(\d[^\"'\s]*)")
    ALLOWED = re.compile(r"^(0x[0-9a-fA-F]+|\d+[GMK]?)$")
    # genimage also accepts a percentage of the available space as size
    PERCENTAGE = re.compile(r"^\d+%$")

    def check_line(self, lineno, text):
        m = self.OPTION.search(strip_comment(text))
        if not m:
            return
        value = m.group(1)
        if self.PERCENTAGE.match(value):
            return
        if not self.ALLOWED.match(value):
            return ["{}:{}: use G, M, K, a 0x prefix or a byte count ({}#writing-genimage-cfg)"
                    .format(self.filename, lineno, self.url_to_manual),
                    text]
        if value[-1] in "GMK":
            return
        count = int(value, 16) if value.startswith("0x") else int(value)
        if count == 0 or count % 1024:
            return
        for suffix, unit in [("G", 1 << 30), ("M", 1 << 20), ("K", 1 << 10)]:
            if count % unit == 0:
                return ["{}:{}: use {}{} instead of {} ({}#writing-genimage-cfg)"
                        .format(self.filename, lineno, count // unit, suffix, value, self.url_to_manual),
                        text]


class _PartitionTypeUuid(_CheckFunction):
    OPTION = re.compile(r"^partition-type-uuid\s*=\s*(\S+)")
    GUID = re.compile(r"^[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$", re.IGNORECASE)
    # See gpt_partition_type_shortcuts in genimage's image-hd.c
    # https://github.com/pengutronix/genimage/blob/master/image-hd.c
    SHORTCUTS = {
        "0fc63daf-8483-4772-8e79-3d69d8477de4": "linux",
        "0657fd6d-a4ab-43c4-84e5-0933c84b4f4f": "swap",
        "933ac7e1-2eb4-4f13-b844-0e14e2aef915": "home",
        "c12a7328-f81f-11d2-ba4b-00a0c93ec93b": "uefi",
        "a19d880f-05fc-4d3b-a006-743f0f84911e": "raid",
        "e6d6d379-f507-44c2-a23c-238f2a3df928": "lvm",
        "ebd0a0a2-b9e5-4433-87c0-68b6b72699c7": "fat32",
        "4778ed65-bf42-45fa-9c5b-287a1dc4aab1": "barebox-state",
        "6c3737f2-07f8-45d1-ad45-15d260aab24d": "barebox-env",
        "8da63339-0007-60c0-c436-083ac8230908": "linux-reserved",
        "3de21764-95bd-54bd-a5c3-4abe786f38a8": "u-boot-env",
        "6523f8ae-3eb1-4e2a-a05a-18b695ae656f": "root-alpha",
        "d27f46ed-2919-4cb8-bd25-9531f3c16534": "root-arc",
        "69dad710-2ce4-4e3c-b16c-21a1d49abed3": "root-arm",
        "b921b045-1df0-41c3-af44-4c6f280d3fae": "root-arm64",
        "993d8d3d-f80e-4225-855a-9daf8ed7ea97": "root-ia64",
        "77055800-792c-4f94-b39a-98c91b762bb6": "root-loongarch64",
        "e9434544-6e2c-47cc-bae2-12d6deafb44c": "root-mips",
        "d113af76-80ef-41b4-bdb6-0cff4d3d4a25": "root-mips64",
        "37c58c8a-d913-4156-a25f-48b1b64e07f0": "root-mips-le",
        "700bda43-7a34-4507-b179-eeb93d7a7ca3": "root-mips64-le",
        "1aacdb3b-5444-4138-bd9e-e5c2239b2346": "root-parisc",
        "1de3f1ef-fa98-47b5-8dcd-4a860a654d78": "root-ppc",
        "912ade1d-a839-4913-8964-a10eee08fbd2": "root-ppc64",
        "c31c45e6-3f39-412e-80fb-4809c4980599": "root-ppc64-le",
        "60d5a7fe-8e7d-435c-b714-3dd8162144e1": "root-riscv32",
        "72ec70a6-cf74-40e6-bd49-4bda08e8f224": "root-riscv64",
        "08a7acea-624c-4a20-91e8-6e0fa67d23f9": "root-s390",
        "5eead9a9-fe09-4a1e-a1d7-520d00531306": "root-s390x",
        "c50cdd70-3862-4cc3-90e1-809a8c93ee2c": "root-tilegx",
        "44479540-f297-41b2-9af7-d131d5f0458a": "root-x86",
        "4f68bce3-e8cd-4db1-96e7-fbcaf984b709": "root-x86-64",
        "e18cf08c-33ec-4c0d-8246-c6c6fb3da024": "usr-alpha",
        "7978a683-6316-4922-bbee-38bff5a2fecc": "usr-arc",
        "7d0359a3-02b3-4f0a-865c-654403e70625": "usr-arm",
        "b0e01050-ee5f-4390-949a-9101b17104e9": "usr-arm64",
        "4301d2a6-4e3b-4b2a-bb94-9e0b2c4225ea": "usr-ia64",
        "e611c702-575c-4cbe-9a46-434fa0bf7e3f": "usr-loongarch64",
        "773b2abc-2a99-4398-8bf5-03baac40d02b": "usr-mips",
        "57e13958-7331-4365-8e6e-35eeee17c61b": "usr-mips64",
        "0f4868e9-9952-4706-979f-3ed3a473e947": "usr-mips-le",
        "c97c1f32-ba06-40b4-9f22-236061b08aa8": "usr-mips64-le",
        "dc4a4480-6917-4262-a4ec-db9384949f25": "usr-parisc",
        "7d14fec5-cc71-415d-9d6c-06bf0b3c3eaf": "usr-ppc",
        "2c9739e2-f068-46b3-9fd0-01c5a9afbcca": "usr-ppc64",
        "15bb03af-77e7-4d4a-b12b-c0d084f7491c": "usr-ppc64-le",
        "b933fb22-5c3f-4f91-af90-e2bb0fa50702": "usr-riscv32",
        "beaec34b-8442-439b-a40b-984381ed097d": "usr-riscv64",
        "cd0f869b-d0fb-4ca0-b141-9ea87cc78d66": "usr-s390",
        "8a4f5770-50aa-4ed3-874a-99b710db6fea": "usr-s390x",
        "55497029-c7c1-44cc-aa39-815ed1558630": "usr-tilegx",
        "75250d76-8cc6-458e-bd66-bd47cc81a812": "usr-x86",
        "8484680c-9521-48c6-9c11-b0720656f69e": "usr-x86-64",
        "fc56d9e9-e6e5-4c06-be32-e74407ce09a5": "root-alpha-verity",
        "24b2d975-0f97-4521-afa1-cd531e421b8d": "root-arc-verity",
        "7386cdf2-203c-47a9-a498-f2ecce45a2d6": "root-arm-verity",
        "df3300ce-d69f-4c92-978c-9bfb0f38d820": "root-arm64-verity",
        "86ed10d5-b607-45bb-8957-d350f23d0571": "root-ia64-verity",
        "f3393b22-e9af-4613-a948-9d3bfbd0c535": "root-loongarch64-verity",
        "7a430799-f711-4c7e-8e5b-1d685bd48607": "root-mips-verity",
        "579536f8-6a33-4055-a95a-df2d5e2c42a8": "root-mips64-verity",
        "d7d150d2-2a04-4a33-8f12-16651205ff7b": "root-mips-le-verity",
        "16b417f8-3e06-4f57-8dd2-9b5232f41aa6": "root-mips64-le-verity",
        "d212a430-fbc5-49f9-a983-a7feef2b8d0e": "root-parisc-verity",
        "906bd944-4589-4aae-a4e4-dd983917446a": "root-ppc64-le-verity",
        "9225a9a3-3c19-4d89-b4f6-eeff88f17631": "root-ppc64-verity",
        "98cfe649-1588-46dc-b2f0-add147424925": "root-ppc-verity",
        "ae0253be-1167-4007-ac68-43926c14c5de": "root-riscv32-verity",
        "b6ed5582-440b-4209-b8da-5ff7c419ea3d": "root-riscv64-verity",
        "7ac63b47-b25c-463b-8df8-b4a94e6c90e1": "root-s390-verity",
        "b325bfbe-c7be-4ab8-8357-139e652d2f6b": "root-s390x-verity",
        "966061ec-28e4-4b2e-b4a5-1f0a825a1d84": "root-tilegx-verity",
        "2c7357ed-ebd2-46d9-aec1-23d437ec2bf5": "root-x86-64-verity",
        "d13c5d3b-b5d1-422a-b29f-9454fdc89d76": "root-x86-verity",
        "8cce0d25-c0d0-4a44-bd87-46331bf1df67": "usr-alpha-verity",
        "fca0598c-d880-4591-8c16-4eda05c7347c": "usr-arc-verity",
        "c215d751-7bcd-4649-be90-6627490a4c05": "usr-arm-verity",
        "6e11a4e7-fbca-4ded-b9e9-e1a512bb664e": "usr-arm64-verity",
        "6a491e03-3be7-4545-8e38-83320e0ea880": "usr-ia64-verity",
        "f46b2c26-59ae-48f0-9106-c50ed47f673d": "usr-loongarch64-verity",
        "6e5a1bc8-d223-49b7-bca8-37a5fcceb996": "usr-mips-verity",
        "81cf9d90-7458-4df4-8dcf-c8a3a404f09b": "usr-mips64-verity",
        "46b98d8d-b55c-4e8f-aab3-37fca7f80752": "usr-mips-le-verity",
        "3c3d61fe-b5f3-414d-bb71-8739a694a4ef": "usr-mips64-le-verity",
        "5843d618-ec37-48d7-9f12-cea8e08768b2": "usr-parisc-verity",
        "ee2b9983-21e8-4153-86d9-b6901a54d1ce": "usr-ppc64-le-verity",
        "bdb528a5-a259-475f-a87d-da53fa736a07": "usr-ppc64-verity",
        "df765d00-270e-49e5-bc75-f47bb2118b09": "usr-ppc-verity",
        "cb1ee4e3-8cd0-4136-a0a4-aa61a32e8730": "usr-riscv32-verity",
        "8f1056be-9b05-47c4-81d6-be53128e5b54": "usr-riscv64-verity",
        "b663c618-e7bc-4d6d-90aa-11b756bb1797": "usr-s390-verity",
        "31741cc4-1a2a-4111-a581-e00b447d2d06": "usr-s390x-verity",
        "2fb4bf56-07fa-42da-8132-6b139f2026ae": "usr-tilegx-verity",
        "77ff5f63-e7b6-4633-acf4-1565b864c0e6": "usr-x86-64-verity",
        "8f461b0d-14ee-4e81-9aa9-049b6fb97abd": "usr-x86-verity",
        "d46495b7-a053-414f-80f7-700c99921ef8": "root-alpha-verity-sig",
        "143a70ba-cbd3-4f06-919f-6c05683a78bc": "root-arc-verity-sig",
        "42b0455f-eb11-491d-98d3-56145ba9d037": "root-arm-verity-sig",
        "6db69de6-29f4-4758-a7a5-962190f00ce3": "root-arm64-verity-sig",
        "e98b36ee-32ba-4882-9b12-0ce14655f46a": "root-ia64-verity-sig",
        "5afb67eb-ecc8-4f85-ae8e-ac1e7c50e7d0": "root-loongarch64-verity-sig",
        "bba210a2-9c5d-45ee-9e87-ff2ccbd002d0": "root-mips-verity-sig",
        "43ce94d4-0f3d-4999-8250-b9deafd98e6e": "root-mips64-verity-sig",
        "c919cc1f-4456-4eff-918c-f75e94525ca5": "root-mips-le-verity-sig",
        "904e58ef-5c65-4a31-9c57-6af5fc7c5de7": "root-mips64-le-verity-sig",
        "15de6170-65d3-431c-916e-b0dcd8393f25": "root-parisc-verity-sig",
        "d4a236e7-e873-4c07-bf1d-bf6cf7f1c3c6": "root-ppc64-le-verity-sig",
        "f5e2c20c-45b2-4ffa-bce9-2a60737e1aaf": "root-ppc64-verity-sig",
        "1b31b5aa-add9-463a-b2ed-bd467fc857e7": "root-ppc-verity-sig",
        "3a112a75-8729-4380-b4cf-764d79934448": "root-riscv32-verity-sig",
        "efe0f087-ea8d-4469-821a-4c2a96a8386a": "root-riscv64-verity-sig",
        "3482388e-4254-435a-a241-766a065f9960": "root-s390-verity-sig",
        "c80187a5-73a3-491a-901a-017c3fa953e9": "root-s390x-verity-sig",
        "b3671439-97b0-4a53-90f7-2d5a8f3ad47b": "root-tilegx-verity-sig",
        "41092b05-9fc8-4523-994f-2def0408b176": "root-x86-64-verity-sig",
        "5996fc05-109c-48de-808b-23fa0830b676": "root-x86-verity-sig",
        "5c6e1c76-076a-457a-a0fe-f3b4cd21ce6e": "usr-alpha-verity-sig",
        "94f9a9a1-9971-427a-a400-50cb297f0f35": "usr-arc-verity-sig",
        "d7ff812f-37d1-4902-a810-d76ba57b975a": "usr-arm-verity-sig",
        "c23ce4ff-44bd-4b00-b2d4-b41b3419e02a": "usr-arm64-verity-sig",
        "8de58bc2-2a43-460d-b14e-a76e4a17b47f": "usr-ia64-verity-sig",
        "b024f315-d330-444c-8461-44bbde524e99": "usr-loongarch64-verity-sig",
        "97ae158d-f216-497b-8057-f7f905770f54": "usr-mips-verity-sig",
        "05816ce2-dd40-4ac6-a61d-37d32dc1ba7d": "usr-mips64-verity-sig",
        "3e23ca0b-a4bc-4b4e-8087-5ab6a26aa8a9": "usr-mips-le-verity-sig",
        "f2c2c7ee-adcc-4351-b5c6-ee9816b66e16": "usr-mips64-le-verity-sig",
        "450dd7d1-3224-45ec-9cf2-a43a346d71ee": "usr-parisc-verity-sig",
        "c8bfbd1e-268e-4521-8bba-bf314c399557": "usr-ppc64-le-verity-sig",
        "0b888863-d7f8-4d9e-9766-239fce4d58af": "usr-ppc64-verity-sig",
        "7007891d-d371-4a80-86a4-5cb875b9302e": "usr-ppc-verity-sig",
        "c3836a13-3137-45ba-b583-b16c50fe5eb4": "usr-riscv32-verity-sig",
        "d2f9000a-7a18-453f-b5cd-4d32f77a7b32": "usr-riscv64-verity-sig",
        "17440e4f-a8d0-467f-a46e-3912ae6ef2c5": "usr-s390-verity-sig",
        "3f324816-667b-46ae-86ee-9b0c0c6c11b4": "usr-s390x-verity-sig",
        "4ede75e2-6ccc-4cc8-b9c7-70334b087510": "usr-tilegx-verity-sig",
        "e7bb33fb-06cf-4e81-8273-e543b413e2e2": "usr-x86-64-verity-sig",
        "974a71c0-de41-43c3-be5d-5c5ccd1ad2c0": "usr-x86-verity-sig",
        "bc13c2ff-59e6-4262-a352-b275fd6f7172": "xbootldr",
        "3b8f8425-20e0-4f3b-907f-1a25a76f98e8": "srv",
        "4d21b016-b534-45c2-a9fb-5c16e091fd2d": "var",
        "7ec6f557-3bc5-4aca-b293-16ef5df639d1": "tmp",
        "773f91ef-66d4-49b5-bd83-d683bf40ad16": "user-home",
    }

    def get_value(self, text):
        m = self.OPTION.search(strip_comment(text))
        return m.group(1) if m else ""


class PartitionTypeUuidCase(_PartitionTypeUuid):
    def check_line(self, lineno, text):
        value = self.get_value(text).strip("\"'")
        if not self.GUID.match(value) or value.lower() in self.SHORTCUTS:
            return
        if value != value.lower():
            return ["{}:{}: partition-type-uuid must be in lower-case ({}#writing-genimage-cfg)"
                    .format(self.filename, lineno, self.url_to_manual),
                    text,
                    value.lower()]


class PartitionTypeUuidQuotes(_PartitionTypeUuid):
    def check_line(self, lineno, text):
        if self.get_value(text).startswith(("\"", "'")):
            return ["{}:{}: partition-type-uuid must not be quoted ({}#writing-genimage-cfg)"
                    .format(self.filename, lineno, self.url_to_manual),
                    text]


class PartitionTypeUuidShortcut(_PartitionTypeUuid):
    def check_line(self, lineno, text):
        part_uuid = self.get_value(text).strip("\"'").lower()
        if len(part_uuid) == 1:
            return ["{}:{}: avoid single letter shortcut for partition-type-uuid ({}#writing-genimage-cfg)"
                    .format(self.filename, lineno, self.url_to_manual),
                    text]
        shortcut = self.SHORTCUTS.get(part_uuid)
        if shortcut:
            return ["{}:{}: use the {} shortcut for partition-type-uuid ({}#writing-genimage-cfg)"
                    .format(self.filename, lineno, shortcut, self.url_to_manual),
                    text]
