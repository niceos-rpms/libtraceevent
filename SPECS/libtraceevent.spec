Name:           libtraceevent
Version:        1.8.4
Release:        1%{?dist}
Summary:        Linux kernel trace event library
Summary(ru):    Библиотека событий трассировки ядра Linux

License:        LGPL-2.0-or-later AND LGPL-2.1-or-later AND GPL-2.0-only AND GPL-2.0-or-later AND LGPL-2.1-only
URL:            https://git.kernel.org/pub/scm/libs/libtrace/libtraceevent.git
Source0:        https://git.kernel.org/pub/scm/libs/libtrace/libtraceevent.git/snapshot/%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

# RU: Group удалён по канонам NiceOS.
# EN: Group tag removed per NiceOS conventions.

%description
libtraceevent is a library that provides APIs for working with Linux kernel tracepoint events. It allows applications to access tracepoint event descriptions and metadata exposed through the tracefs filesystem under the events directory and is commonly used by kernel tracing and analysis tools.

%description -l ru
libtraceevent — библиотека, предоставляющая API для работы с событиями трассировки ядра Linux (tracepoints). Она позволяет получать доступ к описаниям и метаданным tracepoint-событий, размещённых в файловой системе tracefs в каталоге events, и используется инструментами анализа и отладки ядра.

%package        devel
Summary:        Header files for libtraceevent
Summary(ru):    Заголовочные файлы для libtraceevent
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-devel
The %{name}-devel package contains header files and static libraries required for developing applications that use the %{name} library to work with Linux kernel tracepoint events.

%description -l ru -n %{name}-devel
Пакет %{name}-devel содержит заголовочные файлы и статические библиотеки, необходимые для разработки приложений, использующих библиотеку %{name} для работы с событиями трассировки ядра Linux.

%package        -n traceevent-plugins
Summary:        traceevent-plugins
Summary(ru):    traceevent-plugins
Conflicts:      linux-tools < 4.19.138-4

%description -n traceevent-plugins
The traceevent-plugins package contains a set of plugins for the libtraceevent library that extend the processing and interpretation of Linux kernel tracepoint events. These plugins are used by tracing and analysis tools to provide additional decoding and presentation of tracepoint events.

%description -l ru -n traceevent-plugins
Пакет traceevent-plugins содержит набор плагинов для библиотеки libtraceevent, расширяющих возможности обработки и интерпретации событий трассировки ядра Linux. Плагины используются инструментами анализа трассировки для дополнительного декодирования и представления tracepoint-событий.

%prep
%autosetup -p1

%build
%make_build

%install
%make_install %{?_smp_flags} libdir=%{_libdir} prefix=%{_prefix}

%ldconfig_scriptlets

%files
%{_libdir}/libtraceevent.so.*

%files -n %{name}-devel
%{_includedir}/traceevent/*.h
%{_libdir}/libtraceevent.a
%{_libdir}/libtraceevent.so
%{_libdir}/pkgconfig/libtraceevent.pc

%files -n traceevent-plugins
%{_libdir}/traceevent/plugins/*.so

%changelog
* Tue Jan 13 2026 NiceOS Team <niceos@ncsgp.ru> - 1.8.4-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
