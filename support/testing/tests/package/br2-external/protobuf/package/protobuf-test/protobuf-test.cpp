#include <iostream>
#include <string>

#include "test.pb.h"

int main()
{
	TestMessage message;
	message.set_name("Ada");
	message.set_id(42);
	message.add_scores(7);
	message.add_scores(150);

	std::string serialized;
	const std::string expected("\x0a\x03" "Ada" "\x10\x2a\x1a\x03\x07\x96\x01", 12);
	if (!message.SerializeToString(&serialized) || serialized != expected) {
		std::cerr << "Failed to serialize message\n";
		return 1;
	}

	TestMessage parsed;
	if (!parsed.ParseFromString(serialized) ||
	    parsed.name() != "Ada" || parsed.id() != 42 ||
	    parsed.scores_size() != 2 || parsed.scores(0) != 7 ||
	    parsed.scores(1) != 150) {
		std::cerr << "Failed to parse message\n";
		return 1;
	}

	if (parsed.ParseFromString(std::string("\x0a\x05" "A", 3))) {
		std::cerr << "Accepted a truncated message\n";
		return 1;
	}

	return 0;
}
