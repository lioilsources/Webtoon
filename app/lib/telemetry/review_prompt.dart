// Rating prompt (package ol1n_liveops, "review only" setup): the native iOS/Android dialog,
// whose stars the system draws, may come after an episode was read to its end. Whether it comes
// is the package's call (days of use, episodes read, a cool-down after a refusal, at most three a
// year); the app counts nothing.
//
// Never a custom star dialog, a "Do you like the app?" pre-question, a reward for a rating, or a
// button that calls the native dialog. Settings → "Rate the app" opens the store page instead.
// Only the Adults profile is asked; Kids (and no profile yet) never are. Studio builds: off.

import 'dart:async';

import 'package:ol1n_liveops/ol1n_liveops.dart';
import 'package:ol1n_telemetry/ol1n_telemetry.dart';
import 'package:shared_preferences/shared_preferences.dart';

import 'telemetry_dictionary.dart';
import 'telemetry_setup.dart';

/// Numeric App Store id of Toonfork (`apple_id` in StoreMetrics `apps.yaml`).
const kAppStoreId = '6825365010';

/// The success checkpoint (`core_action` of `webtoon` in StoreMetrics `apps.yaml`).
const kCoreAction = 'episode_read';

bool _adults = false;

/// Starts the rating rules for the reader. [adults] is the saved profile.
Future<void> startReviewPrompt({required bool adults}) async {
  _adults = adults;
  final SharedPreferences prefs;
  try {
    prefs = await SharedPreferences.getInstance();
  } catch (_) {
    return; // no plugin on this platform: no prompt
  }
  try {
    await Ol1nLiveOps.init(
      LiveOpsConfig(
        app: kTelemetryApp,
        appVersion: kAppVersion,
        appStoreId: kAppStoreId,
        store: PrefsTelemetryStore(prefs),
        meter: Telemetry.track,
      ),
    );
  } catch (_) {}
}

/// The reader profile changed: only Adults may be asked.
void reviewProfile({required bool adults}) => _adults = adults;

/// An episode was read to its end (its end block came into view).
void episodeReadMoment() {
  if (!_adults || !Ol1nLiveOps.isReady) return;
  Ol1nLiveOps.coreAction(kCoreAction);
  Ol1nLiveOps.review.happyMoment(kCoreAction);
}
