Name:           perl-XML-Filter-BufferText
Version:        1.01
Release:        1%{?dist}
Summary:        Filter to buffer characters() into one SAX event
Summary(ru):    Фильтр: собирает characters() в одно SAX-событие
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/XML-Filter-BufferText
Source0:        https://cpan.metacpan.org/modules/by-module/XML/XML-Filter-BufferText-%{version}.tar.gz
BuildArch:      noarch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  coreutils
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker)
BuildRequires:  perl(strict)
BuildRequires:  perl(warnings)

# RU: Runtime (и чтобы сборка была самодостаточной).
# EN: Runtime deps (also to keep the build self-contained).
BuildRequires:  perl(base)
BuildRequires:  perl(XML::SAX::Base)

# RU: Тесты.
# EN: Tests.
BuildRequires:  perl(Test::More)

Requires:       perl(XML::SAX::Base)

%{?perl_default_filter}

%description
A very simple SAX filter that buffers character data so that multiple
characters() callbacks are combined into a single event.

%description -l ru
Очень простой SAX-фильтр. Многие XML-парсеры имеют право выдавать данные
символов (characters()) не одним куском, а несколькими подряд событиями. Этот
фильтр буферизует последовательные characters() и отдаёт их как одно событие,
чтобы избежать ошибок в обработчиках.

%prep
%autosetup -n XML-Filter-BufferText-%{version}

# RU: У upstream иногда эти файлы “случайно” исполнимые — нормализуем права.
# EN: Upstream sometimes ships these files with an executable bit — normalize modes.
chmod -c 0644 Changes README BufferText.pm || :

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%install
%make_install
%perl_process_packlist
%perl_gen_filelist
%{_fixperms} -c %{buildroot}

%check
%make_build test

%files -f %{name}.files
%doc Changes README

%changelog
* Mon Jan 19 2026 NiceOS Team <niceos@ncsgp.ru> - 1.01-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
