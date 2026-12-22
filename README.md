# PixelOS 17.2 for Sony Xperia XZ2 Compact

**SO-05K Docomo layout only.** This snapshot still uses the product name `custom_apollo`. It is a build reference. Boot, recovery, OTA installation, radio, NFC and camera operation remain unverified. The product fingerprint is inherited from H8324 and cannot identify the partition geometry.

## Fresh checkout

Use a new directory on a Linux Android build host with repo and Git LFS installed. The manifest includes the platform and Sony projects. Avoid adding a second Apollo manifest or invoking Xiaomi roomservice.

```sh
repo init -u https://github.com/quxng-playground/apollo-pixelos.git -b seventeen-qpr2 --git-lfs
repo sync -c -j8
python3 .repo/manifests/apply.py --check
python3 .repo/manifests/apply.py
source build/envsetup.sh
lunch custom_apollo-cp4a-userdebug
m pixelos -k 0
```

The installer checks all 11 patch bases and the SDM845 Soong link before applying changes. Repeating the command skips applied patches. Review local changes before syncing a newer snapshot. The five Sony projects already include their commits. The three WLAN and six techpack projects are independent nested checkouts. Their changes belong in those repositories. Preserve the linkfile in pixelos.xml if refreshing the platform pins.

PixelOS base [9a1763b](https://github.com/PixelOS-AOSP/android_manifest/commit/9a1763be2da6f2763fefac2f0d6e9d381bedbcb8) was resolved with repo manifest -r. This snapshot omits server-specific Soong changes for /opt/ninja and remote execution. The included Blueprint workaround suppresses Siso remote rule metadata. Use a local build environment.

## Engineering logs

Use a separate output directory in a fresh shell to keep the userdebug ZIP.

```sh
export OUT_DIR=out-eng
source build/envsetup.sh
lunch custom_apollo-cp4a-eng
m pixelos -k 0
```

The original userdebug system image has ro.debuggable=0. This tree sets ro.adb.secure=0 for eng. Use eng only on an isolated test device with a trusted USB host. Check the generated properties and partition sizes for each build. For a booting ADB connection, capture `adb logcat -b all -v threadtime`. Early failures may require recovery and /sys/fs/pstore.

## Baseline and verification

The December 22 userdebug build produced a ZIP. The five logical images totaled 4,755,361,792 bytes with 747,565,056 bytes remaining in the 5,502,926,848-byte group. The physical super total is 5,507,121,152 bytes. Product uses 4096-byte EROFS blocks and LZ4HC legacy indexes. The observed incompatibility mask was zero. System remains ext4 for postinstall. Check the actual handset layout before any flash. A complete fresh sync and build from this manifest remain untested.

## Origin of changes

- Sony Tama already includes [retrofit dynamic partitions](https://github.com/quxng-playground/android_device_sony_tama-common/commit/54270414a9072def7e2f2c2305a6c6850d30f880), [the OEM extension](https://github.com/quxng-playground/android_device_sony_tama-common/commit/f704fa43cbcadbe7ad74cbba3fb3ebf14906ef5b) and [aoitsme's Docomo selector](https://github.com/quxng-playground/android_device_sony_tama-common/commit/c769c60b0c4a4d96c9c7082e0bd5e36e0a7c8033). Apollo selects that geometry before including the common board.
- [Surya Clang fix](https://github.com/crdroidandroid/android_kernel_xiaomi_surya/commit/f7dfcd29866bf18f33fb165d04b3407490e79dde) adapted to [Tama 5.4](https://github.com/quxng-playground/kernel_sony_sdm845-5.4/commit/c97dae64fbdad1cc1e49c46dfd367673f67a002e). [Surya BoringSSL change](https://github.com/crdroidandroid/android_kernel_xiaomi_surya/commit/59d76af77ca969f5ed9b4d9758e65cc1243722a1) addresses the same missing ENGINE APIs with a different guard.
- Comparable device work includes [Violet removing disable_configstore](https://github.com/Justadeayo/device_xiaomi_violet/commit/a5cc2725d8a9072fcd0f11c7423b4a6d1465eaea) and [Coffee adapting WFD](https://github.com/ortom-io/android_device_realme_coffee/commit/3a8c4f4acdde42548e6939e858773a26126ceee7). Apollo additionally needs an AudioSystem ABI adapter.
- The WFD linkage matches [K4's libaudiobase fix](https://github.com/genie-rom/android_hardware_lineage_compat/commit/914f0dec5b07c32c5640fa71955109452ae76899). The Ninja workaround matches [Saikrishna1504's Blueprint fix](https://github.com/QPR2-A17-Staging/android_build_blueprint/commit/ef61d4c1f1ffc8a514075f6a4207599810198024).
- Older FCM inputs come from [LineageOS hardware/interfaces](https://github.com/LineageOS/android_hardware_interfaces/tree/34e9eddef3928181297c478b4deea6261840da5a/compatibility_matrices) and [kernel/configs](https://github.com/LineageOS/android_kernel_configs/tree/71d4624dcf9b450b523fe34aa318d209826e8964/r/android-5.4). The snapshot trims obsolete HIDL entries and wires the restored levels to 5.4.
