import os

import infra.basetest


class TestErlangJiffy(infra.basetest.BRTest):
    config = infra.basetest.BASIC_TOOLCHAIN_CONFIG + \
        """
        BR2_PACKAGE_ERLANG=y
        BR2_PACKAGE_ERLANG_JIFFY=y
        BR2_TARGET_ROOTFS_CPIO=y
        # BR2_TARGET_ROOTFS_TAR is not set
        """

    def erl(self, expr):
        cmd = f"erl -noshell -eval '{expr}, halt().'"
        output, exit_code = self.emulator.run(cmd, timeout=60)
        self.assertEqual(exit_code, 0)
        return output

    def test_run(self):
        cpio_file = os.path.join(self.builddir, "images", "rootfs.cpio")
        self.emulator.boot(arch="armv7",
                           kernel="builtin",
                           options=["-initrd", cpio_file])
        self.emulator.login()

        # Encode an Erlang term to JSON.
        output = self.erl('io:format("~s~n", [jiffy:encode({[{<<"name">>, <<"Buildroot">>}, '
                          '{<<"list">>, [1, 2.5, true, null]}]})])')
        self.assertEqual(output, ['{"name":"Buildroot","list":[1,2.5,true,null]}'])

        # Decode JSON, to a map.
        output = self.erl('#{<<"a">> := A, <<"b">> := B} = '
                          'jiffy:decode(<<"{\\"a\\": [1, 2], \\"b\\": \\"x\\"}">>, [return_maps]), '
                          'io:format("~p ~p~n", [A, B])')
        self.assertEqual(output, ['[1,2] <<"x">>'])

        # Invalid JSON raises an error.
        output = self.erl('try jiffy:decode(<<"{bad">>) of _ -> io:format("accepted~n") '
                          'catch error:{_, _} -> io:format("rejected~n") end')
        self.assertEqual(output, ["rejected"])
