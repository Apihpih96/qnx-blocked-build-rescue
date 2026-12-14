# ILLUSTRATIVE TEMPLATE - NOT verified against an authorized SDP 8.0 install.
# The author never ran a qcc build with this file. Before use, replace the
# placeholder compiler names with the exact qcc variants printed by
# `qcc -V` on your authorized host, per QNX SDP 8.0 compiler docs.
if(NOT DEFINED ENV{QNX_HOST} OR "$ENV{QNX_HOST}" STREQUAL "" OR NOT DEFINED ENV{QNX_TARGET} OR "$ENV{QNX_TARGET}" STREQUAL "")
  message(FATAL_ERROR "Set QNX_HOST and QNX_TARGET from your SDP 8.0 environment first.")
endif()
set(CMAKE_SYSTEM_NAME QNX)
set(CMAKE_C_COMPILER   "$ENV{QNX_HOST}/usr/bin/qcc")
set(CMAKE_CXX_COMPILER "$ENV{QNX_HOST}/usr/bin/q++")
set(CMAKE_SYSROOT "$ENV{QNX_TARGET}")
# Add the correct -V<target> flags your qcc -V lists, e.g.:
# add_compile_options(-Vgcc_ntox86_64)
