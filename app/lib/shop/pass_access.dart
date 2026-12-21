import 'package:flutter/foundation.dart';
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:ol1n_pass/ol1n_pass.dart';
import 'package:ol1n_telemetry/ol1n_telemetry.dart';

import '../i18n/ui_strings.dart';
import '../profile/parental_gate.dart';
import 'shop_controller.dart';
import 'store_gateway.dart';

/// Ol1n Pass in Toonfork: owns every product (packs, gamebooks, kits, bundles)
/// next to the app's own purchases; the packs still download from the store
/// screen as with a bundle. Builds without the RevenueCat keys have no Pass at
/// all: no SDK start, no button. The Firebase tester APK and macOS are built
/// without them.
class PassAccess {
  PassAccess._();

  static const _iosKey = String.fromEnvironment('RC_IOS_KEY');
  static const _androidKey = String.fromEnvironment('RC_ANDROID_KEY');
  static const _keychainGroup = String.fromEnvironment('PASS_KEYCHAIN_GROUP');

  static bool get available =>
      !kIsWeb &&
      !kFakeIap &&
      switch (defaultTargetPlatform) {
        TargetPlatform.iOS => _iosKey.isNotEmpty,
        TargetPlatform.android => _androidKey.isNotEmpty,
        _ => false,
      };

  /// Starts the Pass SDK. Not awaited by main(): ownership follows
  /// [PassService.hasPass] whenever it arrives.
  static Future<void> init() async {
    if (!available) return;
    await PassService.instance.init(
      const PassConfig(
        appSlug: 'webtoon',
        // A kids profile exists: no sign-in offered without the parental gate.
        kidsMode: true,
        revenueCatApiKeyIos: _iosKey,
        revenueCatApiKeyAndroid: _androidKey,
        iosKeychainAccessGroup: _keychainGroup,
      ),
    );
  }

  /// Wires the Pass into [shop] when this build has one.
  static ShopController attach(ShopController shop) {
    if (available) {
      final pass = PassService.instance;
      shop.attachPass(pass.hasPass, restore: pass.restore);
    }
    return shop;
  }

  static Future<void> showPaywall(BuildContext context) =>
      showModalBottomSheet<void>(
        context: context,
        isScrollControlled: true,
        useSafeArea: true,
        builder: (context) => Consumer(
          builder: (context, ref, _) {
            final lang = ref.watch(uiLanguageProvider);
            final shop = ref.watch(shopProvider);
            final all = shop.catalog?.bundles
                .where((b) => b.covers.all)
                .firstOrNull;
            final price = all == null ? null : shop.products[all.productId];
            return PassPaywall(
              appUnlock:
                  all == null ||
                      price == null ||
                      shop.entitlements.ownsBundle(all)
                  ? null
                  : PassAppUnlock(
                      title: all.titleIn(lang),
                      price: price.price,
                      onBuy: () =>
                          ref.read(shopProvider.notifier).buy(all.productId),
                    ),
              // Yearly is not sold, and link codes need pass-api.
              showYearly: false,
              showLinkCode: false,
            );
          },
        ),
      );
}

/// Opens the Pass paywall behind the parental gate, like every purchase here;
/// nothing when the build has no Pass.
class PassButton extends ConsumerWidget {
  const PassButton({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    if (!PassAccess.available) return const SizedBox.shrink();
    return TextButton(
      onPressed: () async {
        final passed = await showParentalGate(context, ref);
        Telemetry.track('purchase_gate', {'passed': passed});
        if (passed && context.mounted) await PassAccess.showPaywall(context);
      },
      child: const Text(
        'OL1N PASS',
        style: TextStyle(fontWeight: FontWeight.w800, letterSpacing: 2),
      ),
    );
  }
}
