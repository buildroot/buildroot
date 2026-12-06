import pytest
import checkpackagelib.test_util as util
import checkpackagelib.lib_genimage as m


CommentUnits = [
    ('empty file',
     'any',
     '',
     []),
    ('good',
     'any',
     '# 1MiB - 8KiB, 2 GiB\n',
     []),
    ('no comment',
     'any',
     '\tsize = 30M\n',
     []),
    ('not a size',
     'any',
     '# 1 kernel, 2 Macs, i.MX6\n',
     []),
    ('in a string',
     'any',
     '\timage = "a#4M"\n',
     []),
    ('SI unit',
     'any',
     '# 1MiB - 8KB\n',
     [['any:1: use GiB, MiB or KiB in comments (url#writing-genimage-cfg)',
       '# 1MiB - 8KB\n']]),
    ('lower-case IEC unit',
     'any',
     '# 1 kiB free\n',
     [['any:1: use GiB, MiB or KiB in comments (url#writing-genimage-cfg)',
       '# 1 kiB free\n']]),
    ('IEC unit without B',
     'any',
     '# 16Mi\n',
     [['any:1: use GiB, MiB or KiB in comments (url#writing-genimage-cfg)',
       '# 16Mi\n']]),
    ('lower-case',
     'any',
     '# 1 kB free\n',
     [['any:1: use GiB, MiB or KiB in comments (url#writing-genimage-cfg)',
       '# 1 kB free\n']]),
    ('no B',
     'any',
     '\tsize = 1K # 16M\n',
     [['any:1: use GiB, MiB or KiB in comments (url#writing-genimage-cfg)',
       '\tsize = 1K # 16M\n']]),
    ('mixed',
     'any',
     '# 1MiB + 16mb\n',
     [['any:1: use GiB, MiB or KiB in comments (url#writing-genimage-cfg)',
       '# 1MiB + 16mb\n']]),
    ]


@pytest.mark.parametrize('testname,filename,string,expected', CommentUnits)
def test_CommentUnits(testname, filename, string, expected):
    warnings = util.check_file(m.CommentUnits, filename, string)
    assert warnings == expected


CurlyBrackets = [
    ('empty file',
     'any',
     '',
     []),
    ('good',
     'any',
     'image a {\n'
     '\thdimage {\n'
     '\t}\n'
     '}\n',
     []),
    ('list',
     'any',
     'files = {\n'
     '"a",\n'
     '}\n',
     []),
    ('list on one line',
     'any',
     'holes = {"(440; 512)"}\n',
     []),
    ('list closed after last item',
     'any',
     'files = {\n'
     '"a" }\n',
     []),
    ('brackets in string and comment',
     'any',
     'image = "}{" # }{\n',
     []),
    ('comment after brackets',
     'any',
     'image a { # x\n'
     '} # y\n',
     []),
    ('open on next line',
     'any',
     'image a\n'
     '{\n'
     '}\n',
     [['any:2: open curly bracket must be on the same line as the name (url#writing-genimage-cfg)',
       '{\n']]),
    ('empty node',
     'any',
     'flash {}\n',
     [['any:1: closing curly bracket must be alone on its line (url#writing-genimage-cfg)',
       'flash {}\n']]),
    ('close after option',
     'any',
     'image a {\n'
     '\tsize = 1M }\n',
     [['any:2: closing curly bracket must be alone on its line (url#writing-genimage-cfg)',
       '\tsize = 1M }\n']]),
    ('content after open',
     'any',
     'image a { size = 1M\n'
     '}\n',
     [['any:1: node content must start on a new line (url#writing-genimage-cfg)',
       'image a { size = 1M\n']]),
    ]


@pytest.mark.parametrize('testname,filename,string,expected', CurlyBrackets)
def test_CurlyBrackets(testname, filename, string, expected):
    warnings = util.check_file(m.CurlyBrackets, filename, string)
    assert warnings == expected


EmptyLineAfterNode = [
    ('empty file',
     'any',
     '',
     []),
    ('good',
     'any',
     'image a {\n'
     '\tvfat {\n'
     '\t}\n'
     '\n'
     '\tsize = 1M\n'
     '}\n'
     '\n'
     'image b {\n'
     '}\n',
     []),
    ('last node',
     'any',
     'image a {\n'
     '\tvfat {\n'
     '\t}\n'
     '}\n',
     []),
    ('list',
     'any',
     'vfat {\n'
     '\tfiles = {\n'
     '\t"a"\n'
     '\t}\n'
     '\tlabel = "x"\n'
     '}\n',
     []),
    ('option',
     'any',
     'image a {\n'
     '\tvfat {\n'
     '\t}\n'
     '\tsize = 1M\n'
     '}\n',
     [['any:4: missing empty line after the previous node (url#writing-genimage-cfg)',
       '\tsize = 1M\n']]),
    ('node',
     'any',
     'vfat {\n'
     '\tfile a {\n'
     '\t}\n'
     '\tfile b {\n'
     '\t}\n'
     '}\n',
     [['any:4: missing empty line after the previous node (url#writing-genimage-cfg)',
       '\tfile b {\n']]),
    ('comment',
     'any',
     'image a {\n'
     '}\n'
     '# x\n',
     [['any:3: missing empty line after the previous node (url#writing-genimage-cfg)',
       '# x\n']]),
    ]


@pytest.mark.parametrize('testname,filename,string,expected', EmptyLineAfterNode)
def test_EmptyLineAfterNode(testname, filename, string, expected):
    warnings = util.check_file(m.EmptyLineAfterNode, filename, string)
    assert warnings == expected


Filename = [
    ('genimage.cfg',
     'board/x/genimage.cfg',
     '',
     []),
    ('genimage-efi.cfg',
     'board/x/genimage-efi.cfg',
     '',
     []),
    ('genimage_sdcard.cfg',
     'board/x/genimage_sdcard.cfg',
     '',
     []),
    ('wrong prefix',
     'board/x/sdcard-genimage.cfg',
     '',
     [['board/x/sdcard-genimage.cfg:0: filename must begin with genimage (url#writing-genimage-cfg)']]),
    ('only the directory',
     'genimage/a.cfg',
     '',
     [['genimage/a.cfg:0: filename must begin with genimage (url#writing-genimage-cfg)']]),
    ('genimage.cfg.in',
     'board/x/genimage.cfg.in',
     '',
     []),
    ('genimage.cfg.template',
     'board/x/genimage.cfg.template_spl',
     '',
     []),
    ]


@pytest.mark.parametrize('testname,filename,string,expected', Filename)
def test_Filename(testname, filename, string, expected):
    warnings = util.check_file(m.Filename, filename, string)
    assert warnings == expected


GptPartitionTypeUuid = [
    ('empty file',
     'any',
     '',
     []),
    ('good',
     'any',
     'image a {\n'
     '\thdimage {\n'
     '\t\tpartition-table-type = "gpt"\n'
     '\t}\n'
     '\n'
     '\tpartition b {\n'
     '\t\tpartition-type-uuid = U\n'
     '\t}\n'
     '}\n',
     []),
    ('mbr',
     'any',
     'image a {\n'
     '\thdimage {\n'
     '\t}\n'
     '\tpartition b {\n'
     '\t\tpartition-type = 0xC\n'
     '\t}\n'
     '}\n',
     []),
    ('not in partition table',
     'any',
     'image a {\n'
     '\thdimage {\n'
     '\t\tpartition-table-type = "gpt"\n'
     '\t}\n'
     '\n'
     '\tpartition b {\n'
     '\t\tin-partition-table = "no"\n'
     '\t}\n'
     '}\n',
     []),
    ('gpt only in first image',
     'any',
     'image a {\n'
     '\thdimage {\n'
     '\t\tpartition-table-type = "gpt"\n'
     '\t}\n'
     '\n'
     '}\n'
     'image a {\n'
     '\thdimage {\n'
     '\t}\n'
     '\tpartition b {\n'
     '\t}\n'
     '}\n',
     []),
    ('missing',
     'any',
     'image a {\n'
     '\thdimage {\n'
     '\t\tpartition-table-type = "gpt"\n'
     '\t}\n'
     '\n'
     '\tpartition b {\n'
     '\t\timage = "x"\n'
     '\t}\n'
     '\tpartition c {\n'
     '\t\tpartition-type-uuid = L\n'
     '\t}\n'
     '\tpartition d {\n'
     '\t}\n'
     '}\n',
     [['any:6: GPT partition without partition-type-uuid: b, d (url#writing-genimage-cfg)',
       '\tpartition b {\n']]),
    ('hdimage last',
     'any',
     'image a {\n'
     '\tpartition b {\n'
     '\t}\n'
     '\thdimage {\n'
     '\t\tpartition-table-type = "gpt"\n'
     '\t}\n'
     '\n'
     '}\n',
     [['any:2: GPT partition without partition-type-uuid: b (url#writing-genimage-cfg)',
       '\tpartition b {\n']]),
    ('deprecated gpt option',
     'any',
     'image a {\n'
     '\thdimage {\n'
     '\t\tgpt = true\n'
     '\t}\n'
     '\tpartition b {\n'
     '\t}\n'
     '}\n',
     [['any:5: GPT partition without partition-type-uuid: b (url#writing-genimage-cfg)',
       '\tpartition b {\n']]),
    ('explicitly in partition table',
     'any',
     'image a {\n'
     '\thdimage {\n'
     '\t\tpartition-table-type = "gpt"\n'
     '\t}\n'
     '\n'
     '\tpartition b {\n'
     '\t\tin-partition-table = true\n'
     '\t}\n'
     '}\n',
     [['any:6: GPT partition without partition-type-uuid: b (url#writing-genimage-cfg)',
       '\tpartition b {\n']]),
    ]


@pytest.mark.parametrize('testname,filename,string,expected', GptPartitionTypeUuid)
def test_GptPartitionTypeUuid(testname, filename, string, expected):
    warnings = util.check_file(m.GptPartitionTypeUuid, filename, string)
    assert warnings == expected


Indent = [
    ('empty file',
     'any',
     '',
     []),
    ('good',
     'any',
     '# x\n'
     'image a {\n'
     '\tvfat {\n'
     '\t\tfiles = {\n'
     '\t\t\t"a",\n'
     '\t\t}\n'
     '\t}\n'
     '\n'
     '\t# x\n'
     '\tsize = 1M\n'
     '}\n',
     []),
    ('spaces',
     'any',
     'image a {\n'
     '        size = 1M\n'
     '}\n',
     [['any:2: should be indented with 1 tab(s) (url#writing-genimage-cfg)',
       '        size = 1M\n']]),
    ('tabs and space',
     'any',
     'image a {\n'
     '\t size = 1M\n'
     '}\n',
     [['any:2: should be indented with 1 tab(s) (url#writing-genimage-cfg)',
       '\t size = 1M\n']]),
    ('too many',
     'any',
     '\timage a {\n'
     '}\n',
     [['any:1: should be indented with 0 tab(s) (url#writing-genimage-cfg)',
       '\timage a {\n']]),
    ('closing',
     'any',
     'image a {\n'
     '\tvfat {\n'
     '}\n'
     '}\n',
     [['any:3: should be indented with 1 tab(s) (url#writing-genimage-cfg)',
       '}\n']]),
    ('comment',
     'any',
     'image a {\n'
     '# x\n'
     '}\n',
     [['any:2: should be indented with 1 tab(s) (url#writing-genimage-cfg)',
       '# x\n']]),
    ('unbalanced',
     'any',
     '}\n'
     '}\n',
     []),
    ('placeholder',
     'any',
     'image %IMAGE% {\n'
     '\tfiles = {\n'
     '\t\t#BOOT_FILES#\n'
     '\t}\n'
     '}\n',
     []),
    ]


@pytest.mark.parametrize('testname,filename,string,expected', Indent)
def test_Indent(testname, filename, string, expected):
    warnings = util.check_file(m.Indent, filename, string)
    assert warnings == expected


OptionAssignment = [
    ('empty file',
     'any',
     '',
     []),
    ('good',
     'any',
     '\tsize = 1M\n'
     '\tfiles = {\n',
     []),
    ('append',
     'any',
     '\tfiles += {\n',
     []),
    ('equal in string',
     'any',
     '\texec-pre = "a=b"\n',
     []),
    ('in comment',
     'any',
     '# a=b\n',
     []),
    ('in list',
     'any',
     '\t\t"a=b",\n',
     []),
    ('no spaces',
     'any',
     '\timage="a"\n',
     [["any:1: use one space before and after '=' (url#writing-genimage-cfg)",
       '\timage="a"\n']]),
    ('two spaces after',
     'any',
     '\tsize =  1M\n',
     [["any:1: use one space before and after '=' (url#writing-genimage-cfg)",
       '\tsize =  1M\n']]),
    ('tab before',
     'any',
     '\tsize\t= 1M\n',
     [["any:1: use one space before and after '=' (url#writing-genimage-cfg)",
       '\tsize\t= 1M\n']]),
    ('no space before',
     'any',
     '\tfiles= {\n',
     [["any:1: use one space before and after '=' (url#writing-genimage-cfg)",
       '\tfiles= {\n']]),
    ]


@pytest.mark.parametrize('testname,filename,string,expected', OptionAssignment)
def test_OptionAssignment(testname, filename, string, expected):
    warnings = util.check_file(m.OptionAssignment, filename, string)
    assert warnings == expected


PartitionTypeUuidCase = [
    ('empty file',
     'any',
     '',
     []),
    ('lower-case',
     'any',
     'partition-type-uuid = 2e54b353-1271-4842-806f-e436d6af6985\n',
     []),
    ('shortcut',
     'any',
     'partition-type-uuid = U\n',
     []),
    ('has a shortcut',
     'any',
     'partition-type-uuid = 0FC63DAF-8483-4772-8E79-3D69D8477DE4\n',
     []),
    ('upper-case',
     'any',
     'partition-type-uuid = 2E54B353-1271-4842-806F-E436D6AF6985\n',
     [['any:1: partition-type-uuid must be in lower-case (url#writing-genimage-cfg)',
       'partition-type-uuid = 2E54B353-1271-4842-806F-E436D6AF6985\n',
       '2e54b353-1271-4842-806f-e436d6af6985']]),
    ('placeholder',
     'any',
     'partition-type-uuid = %PARTITION_TYPE%\n',
     []),
    ]


@pytest.mark.parametrize('testname,filename,string,expected', PartitionTypeUuidCase)
def test_PartitionTypeUuidCase(testname, filename, string, expected):
    warnings = util.check_file(m.PartitionTypeUuidCase, filename, string)
    assert warnings == expected


PartitionTypeUuidQuotes = [
    ('empty file',
     'any',
     '',
     []),
    ('good',
     'any',
     'partition-type-uuid = U\n',
     []),
    ('other option',
     'any',
     'partition-uuid = "U"\n',
     []),
    ('quoted',
     'any',
     'partition-type-uuid = "U"\n',
     [['any:1: partition-type-uuid must not be quoted (url#writing-genimage-cfg)',
       'partition-type-uuid = "U"\n']]),
    ]


@pytest.mark.parametrize('testname,filename,string,expected', PartitionTypeUuidQuotes)
def test_PartitionTypeUuidQuotes(testname, filename, string, expected):
    warnings = util.check_file(m.PartitionTypeUuidQuotes, filename, string)
    assert warnings == expected


PartitionTypeUuidShortcut = [
    ('empty file',
     'any',
     '',
     []),
    ('single-letter-shortcut',
     'any',
     'partition-type-uuid = U\n',
     [['any:1: avoid single letter shortcut for partition-type-uuid (url#writing-genimage-cfg)',
       'partition-type-uuid = U\n']]),
    ('shortcut',
     'any',
     'partition-type-uuid = uefi\n',
     []),
    ('no shortcut',
     'any',
     'partition-type-uuid = 2e54b353-1271-4842-806f-e436d6af6985\n',
     []),
    ('placeholder',
     'any',
     'partition-type-uuid = %UUID%\n',
     []),
    ('letter',
     'any',
     'partition-type-uuid = c12a7328-f81f-11d2-ba4b-00a0c93ec93b\n',
     [['any:1: use the uefi shortcut for partition-type-uuid (url#writing-genimage-cfg)',
       'partition-type-uuid = c12a7328-f81f-11d2-ba4b-00a0c93ec93b\n']]),
    ('upper-case',
     'any',
     'partition-type-uuid = 0FC63DAF-8483-4772-8E79-3D69D8477DE4\n',
     [['any:1: use the linux shortcut for partition-type-uuid (url#writing-genimage-cfg)',
       'partition-type-uuid = 0FC63DAF-8483-4772-8E79-3D69D8477DE4\n']]),
    ('root',
     'any',
     'partition-type-uuid = b921b045-1df0-41c3-af44-4c6f280d3fae\n',
     [['any:1: use the root-arm64 shortcut for partition-type-uuid (url#writing-genimage-cfg)',
       'partition-type-uuid = b921b045-1df0-41c3-af44-4c6f280d3fae\n']]),
    ('placeholder',
     'any',
     'partition-type-uuid = %PARTITION_TYPE%\n',
     []),
    ]


@pytest.mark.parametrize('testname,filename,string,expected', PartitionTypeUuidShortcut)
def test_PartitionTypeUuidShortcut(testname, filename, string, expected):
    warnings = util.check_file(m.PartitionTypeUuidShortcut, filename, string)
    assert warnings == expected


SizeNotation = [
    ('empty file',
     'any',
     '',
     []),
    ('suffixes',
     'any',
     'size = 1G\n'
     'offset = 1M\n'
     'size = 1K # x\n',
     []),
    ('zero',
     'any',
     'offset = 0\n',
     []),
    ('hexadecimal',
     'any',
     'offset = 0x201\n',
     []),
    ('byte count',
     'any',
     'offset = 512\n',
     []),
    ('percentage',
     'any',
     'size = 50%\n',
     []),
    ('placeholder',
     'any',
     'offset = %IMXOFFSET%\n',
     []),
    ('other option',
     'any',
     'pebsize = 65536\n',
     []),
    ('quoted',
     'any',
     'size = "1M"\n',
     []),
    ('lower-case',
     'any',
     'size = 1k\n',
     [['any:1: use G, M, K, a 0x prefix or a byte count (url#writing-genimage-cfg)',
       'size = 1k\n']]),
    ('unit',
     'any',
     'size = 1MB\n',
     [['any:1: use G, M, K, a 0x prefix or a byte count (url#writing-genimage-cfg)',
       'size = 1MB\n']]),
    ('useless byte count',
     'any',
     'offset = 1024\n',
     [['any:1: use 1K instead of 1024 (url#writing-genimage-cfg)',
       'offset = 1024\n']]),
    ('useless hexadecimal',
     'any',
     'offset = 0x100000\n',
     [['any:1: use 1M instead of 0x100000 (url#writing-genimage-cfg)',
       'offset = 0x100000\n']]),
    ('placeholder',
     'any',
     'size = %ROOTFS_SIZE%\n',
     []),
    ]


@pytest.mark.parametrize('testname,filename,string,expected', SizeNotation)
def test_SizeNotation(testname, filename, string, expected):
    warnings = util.check_file(m.SizeNotation, filename, string)
    assert warnings == expected
