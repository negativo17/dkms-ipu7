%global commit be28ac0f2c2e7885858b48d24867acdd01f6219a
%global shortcommit %{sub %{commit} 1 7}
%global date 20261123

%global debug_package %{nil}
%global dkms_name ipu7

Name:       dkms-%{dkms_name}
Version:    0^%{date}git%{shortcommit}
Release:    2%{?dist}
Summary:    Kernel drivers for the IPU7 and sensors
License:    GPLv2
URL:        https://github.com/intel/ipu7-drivers
BuildArch:  noarch

Source0:    %{url}/archive/%{commit}.tar.gz#/ipu7-drivers-%{shortcommit}.tar.gz

Provides:   %{dkms_name}-kmod = %{version}
Requires:   dkms
Requires(post): dkms
Requires(preun): dkms
# The Intel CVS (intel_cvs) sensing controller is in the kernel since 7.2, so it
# is no longer built out of tree; the IPU7 still needs it to get the sensor
# handed over from the controller.
Requires:   kernel-modules >= 7.2

%description
Kernel drivers for the IPU7 and sensors. It supports MIPI cameras through the
IPU7 on Intel Lunar Lake and Panther Lake platforms.

On kernels that already ship the intel-ipu7 and intel-ipu7-isys modules, only
the out-of-tree intel-ipu7-psys module is built.

%prep
%autosetup -p1 -n ipu7-drivers-%{commit}
rm -fr .github

sed -i \
    -e 's/PACKAGE_NAME=.*/PACKAGE_NAME=%{dkms_name}/g' \
    -e 's/PACKAGE_VERSION=.*/PACKAGE_VERSION=%{version}/g' \
    dkms.conf

%build

%install
# Create empty tree:
mkdir -p %{buildroot}%{_usrsrc}/%{dkms_name}-%{version}/
cp -fr * %{buildroot}%{_usrsrc}/%{dkms_name}-%{version}/

%post
dkms add -m %{dkms_name} -v %{version} -q || :
# Rebuild and make available for the currently running kernel:
dkms build -m %{dkms_name} -v %{version} -q || :
dkms install -m %{dkms_name} -v %{version} -q --force || :

%preun
# Remove all versions from DKMS registry:
dkms remove -m %{dkms_name} -v %{version} -q --all || :

%files
%{_usrsrc}/%{dkms_name}-%{version}

%changelog
* Mon Nov 30 2026 Simone Caronni <negativo17@gmail.com> - 0^20261123gitbe28ac0-2
- Require dkms for the scriptlets.

* Mon Nov 30 2026 Simone Caronni <negativo17@gmail.com> - 0^20261123gitbe28ac0-1
- Update to latest snapshot.

* Fri Oct 30 2026 Simone Caronni <negativo17@gmail.com> - 0^20261021git484d713-1
- Update to latest snapshot.

* Wed Sep 16 2026 Simone Caronni <negativo17@gmail.com> - 0^20260812git495acc9-2
- Drop the dkms-vision dependency, intel_cvs is in the kernel since 7.2.

* Wed Aug 12 2026 Simone Caronni <negativo17@gmail.com> - 0^20260812git495acc9-1
- Update to latest snapshot.

* Wed Jul 08 2026 Simone Caronni <negativo17@gmail.com> - 0^20260630gitba5db74-2
- Require dkms-vision (Intel CVS kernel module).

* Wed Jul 08 2026 Simone Caronni <negativo17@gmail.com> - 0^20260630gitba5db74-1
- First build.
