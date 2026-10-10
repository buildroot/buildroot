import infra.basetest
from tests.package.test_lua import TestLuaBase


class TestProsody(TestLuaBase):
    rootfs_overlay = \
        infra.filepath("tests/package/test_prosody/rootfs-overlay")
    config = TestLuaBase.config + \
        f"""
        BR2_PACKAGE_LUA=y
        BR2_PACKAGE_LUA_5_4=y
        BR2_PACKAGE_PROSODY=y
        BR2_ROOTFS_OVERLAY="{rootfs_overlay}"
        """

    def lua_dependencies_test(self):
        self.module_test('lfs')         # luafilesystem
        self.module_test('lunbound')    # luaunbound
        self.module_test('lxp')         # luaexpat
        self.module_test('socket')      # luasocket
        self.module_test('ssl')         # luasec

    def prosody_test(self):
        # prosody was launched as service
        cmd = "prosodyctl status"
        output, exit_code = self.emulator.run(cmd)
        self.assertEqual(exit_code, 0)
        self.assertIn("Prosody is running", output[0])
        cmd = "prosodyctl about"
        self.assertRunOk(cmd)

    def test_run(self):
        self.login()
        self.version_test('Lua 5.4')
        self.g_version_test('Lua 5.4')
        self.lua_dependencies_test()
        self.prosody_test()
