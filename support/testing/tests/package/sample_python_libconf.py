import io

import libconf

CONFIG = """
# A libconfig file
name = "Buildroot";
version = 2026;
ratio = 0.5;
enabled = true;
list = ("one", 2, 3.0);
array = [1, 2, 3];
server = {
    host = "localhost";
    ports = [8080, 8443];
};
"""

config = libconf.load(io.StringIO(CONFIG))

assert config.name == "Buildroot"
assert config["version"] == 2026
assert config.ratio == 0.5
assert config.enabled is True
assert config.list == ("one", 2, 3.0)
assert config.array == [1, 2, 3]
assert config.server.host == "localhost"
assert config.server.ports == [8080, 8443]

# Dump it and load it back.
dumped = libconf.dumps(config)
assert libconf.loads(dumped) == config

# Invalid input must raise an error.
try:
    libconf.loads("name = ;")
except libconf.ConfigParseError:
    pass
else:
    raise AssertionError("invalid input was accepted")

print("libconf OK")
