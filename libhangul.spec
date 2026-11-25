#
# Conditional build:
%bcond_without	static_libs	# don't build static libraries
%bcond_without	tests		# don't perform "make check"
#
Summary:	Hangul input library
Summary(pl.UTF-8):	Biblioteka wprowadzania znaków Hangul
Name:		libhangul
Version:	0.2.0
Release:	3
License:	LGPL v2.1+
Group:		Libraries
#Source0Download: https://github.com/libhangul/libhangul/releases
Source0:	https://github.com/libhangul/libhangul/releases/download/%{name}-%{version}/%{name}-%{version}.tar.gz
# Source0-md5:	074d78bf2dd9da73650e26c6a2a772bc
Patch0:		%{name}-malformed-hanja.patch
Patch1:		%{name}-hanja-tests.patch
URL:		https://github.com/libhangul/libhangul
BuildRequires:	check-devel
BuildRequires:	gettext-tools >= 0.23.1
BuildRequires:	pkgconfig
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
libhangul provides common features for Hangul input method programs.

%description -l pl.UTF-8
libhangul udostępnia ogólne funkcje dla programów wykorzystujących
metodę wprowadzania znaków Hangul

%package devel
Summary:	Header files for libhangul library
Summary(pl.UTF-8):	Pliki nagłówkowe biblioteki libhangul
Group:		Development/Libraries
Requires:	%{name} = %{version}-%{release}

%description devel
Header files for libhangul library.

%description devel -l pl.UTF-8
Pliki nagłówkowe biblioteki libhangul.

%package static
Summary:	Static libhangul library
Summary(pl.UTF-8):	Statyczna biblioteka libhangul
Group:		Development/Libraries
Requires:	%{name}-devel = %{version}-%{release}

%description static
Static libhangul library.

%description static -l pl.UTF-8
Statyczna biblioteka libhangul.

%package apidocs
Summary:	libhangul API documentation
Summary(pl.UTF-8):	Dokumentacja API biblioteki libhangul
Group:		Documentation

%description apidocs
API and internal documentation for libhangul library.

%description apidocs -l pl.UTF-8
Dokumentacja API biblioteki libhangul.

%prep
%setup -q
%patch -P0 -p1
%patch -P1 -p1

%build
%configure \
	%{!?with_static_libs:--disable-static}
%{__make}

%if %{with tests}
%{__make} -C test check
%endif

%install
rm -rf $RPM_BUILD_ROOT

%{__make} install \
	DESTDIR=$RPM_BUILD_ROOT

# obsoleted by pkg-config
%{__rm} $RPM_BUILD_ROOT%{_libdir}/*.la

%find_lang %{name}

%clean
rm -rf $RPM_BUILD_ROOT

%post	-p /sbin/ldconfig
%postun	-p /sbin/ldconfig

%files -f %{name}.lang
%defattr(644,root,root,755)
%doc AUTHORS ChangeLog NEWS README
%attr(755,root,root) %{_bindir}/hangul
%attr(755,root,root) %{_libdir}/libhangul.so.*.*.*
%attr(755,root,root) %ghost %{_libdir}/libhangul.so.1
%{_datadir}/%{name}

%files devel
%defattr(644,root,root,755)
%attr(755,root,root) %{_libdir}/libhangul.so
%{_includedir}/hangul-1.0
%{_pkgconfigdir}/libhangul.pc

%if %{with static_libs}
%files static
%defattr(644,root,root,755)
%{_libdir}/libhangul.a
%endif
