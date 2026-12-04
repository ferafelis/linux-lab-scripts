Name:           count-files
Version:        %{pkg_version}
Release:        1%{?dist}
Summary:        Script to count files in a directory

License:        MIT
URL:            https://github.com/ferafelis/linux-lab-scripts
Source0:        %{name}-%{version}.tar.gz
BuildArch:      noarch
Requires:       bash
Requires:       coreutils
Requires:       findutils

%description
A Bash script that counts files with a specified extension,
directories and symbolic links in a selected directory.
It also calculates the total size of matching files.
'Version 2.0' The default file extension is loaded from a configuration file.

%prep
%setup -q

%pre
if [ -e /etc/count-files.conf ] && [ ! -f /etc/count-files.conf ]; then
    echo "Error: /etc/count-files.conf is not a regular file." >&2
    exit 1
fi

%install
mkdir -p %{buildroot}%{_bindir}
install -m 755 count_files.sh %{buildroot}%{_bindir}/count_files

mkdir -p %{buildroot}%{_sysconfdir}
install -m 644 count-files.conf %{buildroot}%{_sysconfdir}/count-files.conf

mkdir -p %{buildroot}%{_mandir}/man1
install -m 644 count_files.1 %{buildroot}%{_mandir}/man1/count_files.1

%files
%{_bindir}/count_files
%{_mandir}/man1/count_files.1*
%config(noreplace) %{_sysconfdir}/count-files.conf

%post
if command -v mandb >/dev/null 2>&1; then
    mandb -q || :
fi

echo "count-files has been installed."
echo "Usage: count_files DIRECTORY"
echo "Manual: man count_files"

%changelog
* Wed Nov 18 2026 Anna Lazarenko <lazarenkoanna080@gmail.com> - 2.0-1
- Added support for a configurable default file extension

* Mon Nov 16 2026 Anna Lazarenko <lazarenkoanna080@gmail.com> - 1.0-1
- Initial package release
