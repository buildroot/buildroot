################################################################################
#
# perl-crypt-sysrandom
#
################################################################################

PERL_CRYPT_SYSRANDOM_VERSION = 0.008
PERL_CRYPT_SYSRANDOM_SOURCE = Crypt-SysRandom-$(PERL_CRYPT_SYSRANDOM_VERSION).tar.gz
PERL_CRYPT_SYSRANDOM_SITE = $(BR2_CPAN_MIRROR)/authors/id/L/LE/LEONT
PERL_CRYPT_SYSRANDOM_LICENSE = Artistic or GPL-1.0+
PERL_CRYPT_SYSRANDOM_LICENSE_FILES = LICENSE
PERL_CRYPT_SYSRANDOM_DISTNAME = Crypt-SysRandom

$(eval $(perl-package))
