// Ol1n Pass: owns every product while it lasts, never saved, part of Restore purchases.

import 'package:flutter/foundation.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:webtoon/shop/entitlements.dart';
import 'package:webtoon/shop/shop_controller.dart';
import 'package:webtoon/shop/store_gateway.dart';

import 'shop_fakes.dart';

void main() {
  Future<(ShopController, FakeStoreGateway, MemoryEntitlementStore)> startShop({
    required ValueNotifier<bool> pass,
    Future<void> Function()? restorePass,
  }) async {
    final gateway = FakeStoreGateway();
    final store = MemoryEntitlementStore();
    final c = ShopController(
      gateway: gateway,
      catalogs: FakeCatalogRepository(testCatalog()),
      entitlementRepo: EntitlementRepository(store),
      installer: FakeInstaller(),
      onPacksChanged: () {},
    );
    addTearDown(c.dispose);
    // As the provider does: attached before start().
    c.attachPass(pass, restore: restorePass);
    await c.start();
    return (c, gateway, store);
  }

  test(
    'the Pass unlocks every pack while it lasts, and a refund takes it back',
    () async {
      final pass = ValueNotifier(false);
      final (c, _, store) = await startShop(pass: pass);
      final catalog = c.state.catalog!;
      final paid = catalog.pack('kids-1')!;
      expect(c.state.unlocked(paid), isFalse);

      pass.value = true;
      for (final p in catalog.packs) {
        expect(c.state.unlocked(p), isTrue, reason: p.id);
      }
      for (final b in catalog.bundles) {
        expect(c.state.entitlements.ownsBundle(b), isTrue, reason: b.id);
      }
      expect(store.saved, isEmpty);

      pass.value = false;
      expect(c.state.unlocked(paid), isFalse);
    },
  );

  test('a purchase while the Pass is on keeps the Pass', () async {
    final pass = ValueNotifier(true);
    final (c, _, _) = await startShop(pass: pass);
    await c.buy('pack_kids_1');
    await pumpEventQueue();
    expect(c.state.entitlements.pass, isTrue);
    expect(c.state.entitlements.receipts.keys, contains('pack_kids_1'));
  });

  test('Restore purchases restores the Pass too', () async {
    var passRestores = 0;
    final (c, gateway, _) = await startShop(
      pass: ValueNotifier(false),
      restorePass: () async => passRestores++,
    );
    await c.restore();
    expect(passRestores, 1);
    expect(gateway.restoreCalls, 1);
  });

  test('Pass products are left to RevenueCat', () {
    expect(
      InAppPurchaseGateway.isPassProduct('com.ol1n.pass.lifetime.webtoon'),
      isTrue,
    );
    expect(InAppPurchaseGateway.isPassProduct('pass_lifetime'), isTrue);
    expect(InAppPurchaseGateway.isPassProduct('pack_kids_1'), isFalse);
  });

  test('the Pass is never saved with the receipts', () {
    const e = Entitlements({}, {}, true);
    expect(e.ownsProduct('anything'), isTrue);
    expect(e.withPass(false).ownsProduct('anything'), isFalse);
  });
}
