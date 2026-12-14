%global luaver %(lua -e 'print(_VERSION)' | cut -d ' ' -f 2)
%global lualibdir %{_libdir}/lua/%{luaver}
%global luapkgdir %{_datadir}/lua/%{luaver}

Name:		luaossl
Version:	20260910
Release:	1
Summary:	OpenSSL binding for Lua
License:	MIT
Group:		Development/Other
URL:		https://github.com/wahern/luaossl
Source0:	https://github.com/wahern/luaossl/archive/refs/tags/rel-%{version}.tar.gz#/luaossl-%{version}.tar.gz

BuildRequires:	make
BuildRequires:	lua-devel
BuildRequires:	lua
BuildRequires:	pkgconfig(libssl)
Requires:	lua

%description
luaossl is a comprehensive binding to OpenSSL. Prosody plugins from
Jitsi Meet load it as the openssl module.

%prep
%autosetup -n luaossl-rel-%{version}

%build
# Do not build the LuaJIT module. LUA_APIS would otherwise pick up
# every Lua that has headers on the build host.
%make_build -f GNUmakefile \
	prefix=%{_prefix} \
	libdir=%{_libdir} \
	datadir=%{_datadir} \
	LUA_APIS=%{luaver} \
	lua54cpath=%{lualibdir} \
	lua54path=%{luapkgdir} \
	CC=%{__cc} \
	CFLAGS="%{optflags}" \
	LIBS="-llua"

%install
make -f GNUmakefile install \
	DESTDIR=%{buildroot} \
	prefix=%{_prefix} \
	libdir=%{_libdir} \
	datadir=%{_datadir} \
	LUA_APIS=%{luaver} \
	lua54cpath=%{lualibdir} \
	lua54path=%{luapkgdir} \
	CC=%{__cc} \
	CFLAGS="%{optflags}" \
	LIBS="-llua"

%check
export LUA_CPATH="%{buildroot}%{lualibdir}/?.so;;"
export LUA_PATH="%{buildroot}%{luapkgdir}/?.lua;%{buildroot}%{luapkgdir}/?/init.lua;;"
# digest, hmac, and pkey are submodules of the same _openssl.so.
lua -e 'require("openssl"); local d = require("openssl.digest"); local h = require("openssl.hmac"); local p = require("openssl.pkey"); assert(d.new and h.new and p.new); local c = d.new("sha256"); c:update("abc"); assert(#c:final() == 32)'

%files
%doc LICENSE doc
%{lualibdir}/_openssl.so
%{luapkgdir}/openssl.lua
%{luapkgdir}/openssl
