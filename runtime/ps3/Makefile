.SUFFIXES:

TITLE := SB3 PS3 Runtime
APPID := LUCX00001
CONTENTID := UP0001-$(APPID)_00-0000000000000000

include $(PSL1GHT)/ppu_rules

# GNU Make defines LD=ld by default; force the PPU cross-linker.
export LD := $(PREFIX)gcc
# HEN homebrew uses a fake NPDRM SELF; avoid the crashing retail signer in this toolchain image.
export SELF_NPDRM := $(FSELF_NPDRM)

TARGET := SB3PS3Runtime
BUILD := build
SOURCES := source
DATA :=
INCLUDES := source

ifneq ($(BUILD),$(notdir $(CURDIR)))
export OUTPUT := $(CURDIR)/$(TARGET)
export VPATH := $(foreach dir,$(SOURCES),$(CURDIR)/$(dir))
export DEPSDIR := $(CURDIR)/$(BUILD)
export BUILDDIR := $(CURDIR)/$(BUILD)
CFILES := $(foreach dir,$(SOURCES),$(notdir $(wildcard $(dir)/*.c)))
export OFILES := $(CFILES:.c=.o)
export INCLUDE := $(foreach dir,$(INCLUDES),-I$(CURDIR)/$(dir)) $(LIBPSL1GHT_INC)
export LIBPATHS := $(LIBPSL1GHT_LIB)

.PHONY: all pkg clean
all: $(BUILD)
$(BUILD):
	@[ -d $@ ] || mkdir -p $@
	@$(MAKE) --no-print-directory -C $(BUILD) -f $(CURDIR)/Makefile

pkg: $(BUILD) $(OUTPUT).pkg

clean:
	@rm -rf $(BUILD) $(OUTPUT).elf $(OUTPUT).self $(OUTPUT).pkg $(OUTPUT).gnpdrm.pkg
else
DEPENDS := $(OFILES:.o=.d)
$(OUTPUT).self: $(OUTPUT).elf
-include $(DEPENDS)
endif
