.SUFFIXES:
ifeq ($(strip $(PSL1GHT)),)
$(error PSL1GHT no está definido. Configurá el SDK de PS3.)
endif
TITLE ?= SB3 PS3 Runtime
APPID ?= LUCX00001
CONTENTID ?= UP0001-$(APPID)_00-0000000000000000
include $(PSL1GHT)/ppu_rules
TARGET := SB3PS3Runtime
BUILD := build
SOURCES := source
DATA :=
INCLUDES := source
PKGFILES := $(CURDIR)/pkgfiles
export OUTPUT := $(CURDIR)/$(TARGET)
.PHONY: all pkg clean
all: $(BUILD)
$(BUILD):
	@[ -d $@ ] || mkdir -p $@
	@$(MAKE) --no-print-directory -C $(BUILD) -f $(CURDIR)/Makefile
pkg: $(BUILD) $(OUTPUT).pkg
clean:
	@rm -rf $(BUILD) $(OUTPUT).elf $(OUTPUT).self $(OUTPUT).pkg $(OUTPUT).gnpdrm.pkg
