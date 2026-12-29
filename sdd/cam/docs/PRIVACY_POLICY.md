# Privacy Policy for GeoNote Cam

**Last updated:** October 25, 2026 (version 1.0.3)

GeoNote Cam ("we", "our", or "the app") is committed to protecting your privacy. This Privacy Policy describes how we handle information in connection with the GeoNote Cam mobile application for Android.

---

## 1. Information We Collect and How We Use It

GeoNote Cam is designed as a standalone camera utility that imprints contextual metadata (timestamp, GPS coordinates, resolved address, and user notes) directly onto photographs taken by the user.

### a. Camera
- **Usage:** The app requests camera access (`android.permission.CAMERA`) solely to provide the live camera viewfinder, adjust camera settings (flash, lens switching), and capture photographs.
- **Data Retention:** Images captured by the camera are processed on-device and saved directly to your local device storage through `MediaStore`, in the app's own folder `DCIM/GeoNoteCam` (or `Pictures/GeoNoteCam` if you choose it in Settings). If the shared storage is not available, the photo is saved in the app's private folder. On Android 8 and 9 the app asks for the storage write permission only to save into that folder. We do **not** upload or transmit your photos to any remote server or third party.

### b. Location Data (GPS & Geocoding)
- **Usage:** The app requests location access (`ACCESS_FINE_LOCATION` and `ACCESS_COARSE_LOCATION`) strictly when capturing photos to determine your geographical coordinates (latitude, longitude, altitude) and reverse-geocode your approximate street address to stamp them onto your photo watermark.
- **Background Location:** GeoNote Cam does **not** access your location in the background. Location is requested and accessed exclusively while the app is in the foreground and actively capturing or previewing.
- **Data Sharing:** Location data is stamped onto the physical photograph saved on your device and recorded in EXIF metadata. It is never sold, shared, or sent to external servers by GeoNote Cam.

### c. Orientation Sensors (Compass and Level)
- **Usage:** The app reads the device's motion sensors (accelerometer, gravity and magnetometer) while the camera screen is open to show the level, rotate the controls and, if you enable the compass field, stamp the heading on the photo. On-device location is used only to correct the compass with the local magnetic declination.
- **Data Retention:** Sensor readings are processed in memory and are never stored or sent anywhere. The heading is saved only inside the photos where you enabled it (watermark and EXIF/XMP metadata).
- These sensors do not require any permission.

### d. Importing Existing Photos ("Stamp existing photo")
- **Usage:** When you choose "Stamp existing photo" in the gallery, the system photo picker lets you select a single image. GeoNote Cam receives temporary access to that image only; it does not request permission to read your photo library.
- **Processing:** The selected image and its EXIF date and coordinates are read on your device to draw the watermark. A new stamped copy is saved in the app's folder; the original image is never modified, uploaded or shared.

### e. Watermark Logo
- **Usage:** If you add a logo to your watermark, the image you pick is copied and resized into the app's private storage on your device so it can be stamped on new photos. You can remove it at any time from Settings; it is also deleted if you uninstall the app.

### f. Sharing Photos
- **Usage:** Photos are shared only when you tap "Share", through the Android share sheet and the app you choose. By default the app sends a temporary copy **without location** (coordinates, altitude, heading and address are removed from the metadata); the visible watermark is not changed. The temporary copies are kept in the app's cache and cleaned up automatically.

### g. Watermark Profiles, Notes and Preferences
- Your watermark profiles, recent and pinned notes, project and author names, photo counter, camera preferences and app language are stored only on your device (Jetpack DataStore) and are removed when you uninstall the app.

### h. Diagnostics and Analytics (Firebase and Huawei AppGallery Connect)
To continuously improve application stability and performance, GeoNote Cam integrates Google Firebase services:
- **Firebase Crashlytics:** Collects anonymized crash stack traces, device model, operating system version, and system logs at the time of an unhandled exception to help us identify and fix bugs.
- **Firebase Analytics:** Collects non-identifiable usage statistics (such as screen views and feature usage) to understand how the app is utilized.
- All telemetry data handled by Google Firebase is subject to the [Google Privacy Policy](https://policies.google.com/privacy).
- **Huawei AppGallery version:** the equivalent services from Huawei AppGallery Connect (HiAnalytics, Crash Service and Remote Configuration) are used instead of Firebase, subject to the [Huawei privacy statement](https://consumer.huawei.com/en/privacy/privacy-policy/).
- Analytics events never include photo contents, coordinates, addresses, notes, project or author names.

---

## 2. Data Storage and Retention
- All photographs, watermark settings, profiles, logo and custom field notes are stored strictly locally on your device.
- We do not operate external user account databases. You do not need to register, log in, or provide personal identity data (name, email, phone number) to use the application.

---

## 3. Third-Party Services
GeoNote Cam uses the following third-party libraries and services:
- **Google Play Services (Fused Location Provider & Geocoder):** To obtain on-device GPS coordinates and address information.
- **Google Firebase (Crashlytics, Analytics & Remote Config):** For crash reporting, anonymous telemetry and feature configuration.
- **Huawei Mobile Services (Location Kit) and AppGallery Connect:** In the Huawei AppGallery version, for location and the equivalent diagnostics and configuration services.

---

## 4. Children's Privacy
GeoNote Cam does not knowingly collect or solicit personal information from children under the age of 13. The application is a general-purpose camera tool intended for professional, educational, and personal documentation.

---

## 5. Security
We implement strict design and engineering standards to ensure your data stays secure. Processing of photos and watermarks occurs locally in memory (`Dispatchers.Default`) without cloud transmission.

---

## 6. Changes to This Privacy Policy
We may update this Privacy Policy from time to time. Any changes will be posted on this page with an updated revision date.

---

## 7. Contact Us
If you have questions or concerns regarding this Privacy Policy or the data practices of GeoNote Cam, please contact us at:
- **Developer / Support:** David Bernardo
- **Repository / Issues:** [https://github.com/dhbernardo/notecam-android](https://github.com/dhbernardo/notecam-android)
