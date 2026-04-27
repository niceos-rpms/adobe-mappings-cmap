Name:               adobe-mappings-cmap
Version:            20231115
Release:            1%{?dist}
Summary:            Adobe character mapping data set for converting between different encodings
Summary(ru):        Набор данных сопоставления символов Adobe для преобразования между различными кодировками

License:            BSD-3-Clause
URL:                https://www.adobe.com/
Source0:            https://github.com/adobe-type-tools/cmap-resources/archive/%{version}.tar.gz#/cmap-resources-%{version}.tar.gz

Packager:           NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:             NiceSOFT
Distribution:       NiceOS.Core
BugURL:             https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:          noarch

BuildRequires:      git
BuildRequires:      make

Provides:           cmap-resources = %{version}-6.%{release}
Obsoletes:          cmap-resources < 2019.07.30-6
Provides:           cmap-resources-cns1-6 = %{version}-6.%{release}
Obsoletes:          cmap-resources-cns1-6 < 2019.07.30-6
Provides:           cmap-resources-cns1-7 = %{version}-6.%{release}
Obsoletes:          cmap-resources-cns1-7 < 2019.07.30-6
Provides:           cmap-resources-gb1-5 = %{version}-6.%{release}
Obsoletes:          cmap-resources-gb1-5 < 2019.07.30-6
Provides:           cmap-resources-identity-0 = %{version}-6.%{release}
Obsoletes:          cmap-resources-identity-0 < 2019.07.30-6
Provides:           cmap-resources-japan1-7 = %{version}-6.%{release}
Obsoletes:          cmap-resources-japan1-7 < 2019.07.30-6
Provides:           cmap-resources-korea1-2 = %{version}-6.%{release}
Obsoletes:          cmap-resources-korea1-2 < 2019.07.30-6
Provides:           cmap-resources-kr-9 = %{version}-6.%{release}
Obsoletes:          cmap-resources-kr-9 < 2019.07.30-6

%description
This package provides Adobe CMap (Character Map) resources used to map character
codes to glyph identifiers. These mapping tables are required by various
applications (for example, document rendering and printing stacks) to correctly
handle fonts and encodings.

%description -l ru
Пакет содержит ресурсы Adobe CMap (таблицы сопоставления символов), используемые
для преобразования кодов символов в идентификаторы глифов. Эти таблицы нужны
различным приложениям (например, стеку отображения и печати документов) для
корректной работы со шрифтами и кодировками.

%package deprecated
Summary:            Deprecated Adobe character mapping files
Summary(ru):        Устаревшие файлы сопоставления символов Adobe
Requires:           %{name} = %{version}-%{release}

Provides:           cmap-resources-japan2-0 = %{version}-6.%{release}
Obsoletes:          cmap-resources-japan2-0 < 2019.07.30-6

%description -n %{name}-deprecated
This subpackage contains deprecated Adobe CMap resources. These files are no
longer maintained and are kept for compatibility with consumers that still
expect them.

%description -l ru -n %{name}-deprecated
Подпакет содержит устаревшие ресурсы Adobe CMap. Эти файлы больше не
поддерживаются и сохранены для совместимости с программами, которым они всё ещё
нужны.

%package devel
Summary:            Development files for creating fonts using Adobe character mapping tables
Summary(ru):        Файлы для разработки для создания шрифтов с использованием таблиц сопоставления символов Adobe
Requires:           %{name} = %{version}-%{release}
Requires:           %{name}-deprecated = %{version}-%{release}

%description -n %{name}-devel
This subpackage provides development-related resources for use with
adobe-mappings-cmap.

%description -l ru -n %{name}-devel
Подпакет содержит ресурсы, необходимые для разработки, связанной с
adobe-mappings-cmap.

%prep
%autosetup -n cmap-resources-%{version} -S git

%build
# RU: В этом пакете компиляция не требуется.
# EN: No compilation is required for this package.

%install
%make_install prefix=%{_prefix}

install -m 0755 -d %{buildroot}%{_datadir}/adobe/resources/mapping

for dir in CNS1 GB1 Identity Japan1 Korea1 KR Manga1 deprecated; do
    install -m 0755 -d %{buildroot}%{_datadir}/adobe/resources/mapping/$dir
    if [ -d mapping/$dir ]; then
        install -m 0644 -p mapping/$dir/* %{buildroot}%{_datadir}/adobe/resources/mapping/$dir/ || true
    fi
done

# Generate the macro containing the root path to our mappings files:
install -m 0755 -d %{buildroot}%{_rpmconfigdir}/macros.d
 
cat > %{buildroot}%{_rpmconfigdir}/macros.d/macros.%{name} << _EOF
%%adobe_mappings_rootpath     %{_datadir}/adobe/resources/mapping/
_EOF

%files
%doc README.md VERSIONS.txt
%license LICENSE.md
 
# Necessary directories ownership (to remove them correctly when uninstalling):
%dir %{_datadir}/adobe
%dir %{_datadir}/adobe/resources
%dir %{_datadir}/adobe/resources/mapping
 
%{_datadir}/adobe/resources/mapping/CNS1
%{_datadir}/adobe/resources/mapping/GB1
%{_datadir}/adobe/resources/mapping/Identity
%{_datadir}/adobe/resources/mapping/Japan1
%{_datadir}/adobe/resources/mapping/Korea1
%{_datadir}/adobe/resources/mapping/KR
%{_datadir}/adobe/resources/mapping/Manga1

%files -n %{name}-deprecated
%{_datadir}/adobe/resources/mapping/deprecated/

%files -n %{name}-devel
%{_rpmconfigdir}/macros.d/macros.%{name}

%changelog
* Wed Jan 21 2026 NiceOS Team <niceos@ncsgp.ru> - 20231115-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
