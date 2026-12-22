################################################################################
#
# protobuf-test
#
################################################################################

PROTOBUF_TEST_DEPENDENCIES = host-pkgconf host-protobuf protobuf

ifeq ($(BR2_TOOLCHAIN_HAS_LIBATOMIC),y)
PROTOBUF_TEST_LDLIBS += -latomic
endif

define PROTOBUF_TEST_BUILD_CMDS
	$(HOST_DIR)/bin/protoc -I$(PROTOBUF_TEST_PKGDIR) \
		--cpp_out=$(@D) $(PROTOBUF_TEST_PKGDIR)/test.proto
	flags="`$(PKG_CONFIG_HOST_BINARY) --cflags --libs protobuf-lite`" && \
		$(TARGET_CXX) $(TARGET_CXXFLAGS) -std=c++17 -I$(@D) \
		-o $(@D)/protobuf-test $(PROTOBUF_TEST_PKGDIR)/protobuf-test.cpp \
		$(@D)/test.pb.cc $(TARGET_LDFLAGS) $$flags $(PROTOBUF_TEST_LDLIBS)
endef

define PROTOBUF_TEST_INSTALL_TARGET_CMDS
	$(INSTALL) -D -m 0755 $(@D)/protobuf-test $(TARGET_DIR)/usr/bin/protobuf-test
endef

$(eval $(generic-package))
