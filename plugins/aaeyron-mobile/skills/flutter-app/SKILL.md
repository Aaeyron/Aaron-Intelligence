---
name: flutter-app
description: Builds, structures, tests and releases Flutter mobile apps with safe, simple defaults. Use when creating a Flutter app, adding features or screens to one, connecting it to Supabase or an API, adding on-device or cloud AI to it, writing widget tests, or preparing an Android or iOS release.
---

# flutter-app

Simple structure, few packages, testable from the start.

## Defaults

| Concern | Default | Switch only if |
|---|---|---|
| Structure | feature-first folders: `lib/features/<feature>/{data,logic,ui}`, plus `lib/core` | — |
| State | Riverpod, or plain `ChangeNotifier` for small apps | existing app uses another |
| Navigation | go_router | — |
| Backend | supabase_flutter, or `http`/`dio` to your API | — |
| Models | plain Dart classes with `fromJson`/`toJson`; add freezed only when models grow | — |
| Local storage | shared_preferences for settings; drift or sqflite for offline data | — |
| Secrets | none in the app; call your backend for anything needing a key | — |
| Lints | flutter_lints (or very_good_analysis) from day one | — |

Prefer first-party and widely used packages. Every new package needs a reason in
`DECISIONS.md`; check its maintenance and platform support on pub.dev first.

## AI inside a Flutter app

- Cloud LLM: the app calls your backend endpoint; the backend calls the model
  (see `llm-feature-safety`). Never ship an API key in the app bundle.
- On-device ML (OCR, classification): prefer platform ML kits or TFLite models with a
  maintained plugin; test on a low-end Android device; measure app size and memory.
- Always show loading, error and offline states for AI calls.

## Build loop

1. Write the model and logic with unit tests (`flutter test`).
2. Build the UI; add a widget test for the main path of each screen.
3. Handle loading, empty, error and offline states on every data screen.
4. Accessibility: `Semantics` labels on icon buttons, sufficient contrast, text scaling up
   to 200% without overflow, minimum 48x48 tap targets.
5. Run `flutter analyze` with zero warnings before calling a task done.

## Release checklist

- App id, name, icons and splash set; versionCode / build number bumped.
- Android: release signing configured, keystore NOT in the repo; minify tested.
- iOS: bundle id, signing team, permission strings (camera, photos, location) written in
  plain words.
- Permissions requested only when the feature is used, with a reason screen.
- Privacy policy URL ready (stores require it when you collect data).
- Test the release build on a real device, not only debug.
