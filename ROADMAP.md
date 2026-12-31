# ROADMAP — Webtoon

Interaktivní webtoon / gamebooky „Toonfork“: LLM storyboard + SDXL panely na SPARKu, Flutter čtečka, Go backend nad Postgresem, Python prototyp m0.

Rozdíl mezi plánem a skutečným stavem k **31. 12. 2026**, ověřeno proti hlavní větvi repa. Co z repa ověřit nejde, je označené „neověřeno“.

## Stav

- Stav: aktivní (příprava vydání do obchodů, IAP balíčky gamebooků)
- Poslední commit 2026-12-29
- Sdílené balíčky: Ol1n Pass, telemetrie, žádost o hodnocení

## Zbývá

- [ ] Vydání: App Store Connect (názvy, kategorie Books, věkové hodnocení 16+, App Privacy, verze per locale v 12 jazycích) a Google Play (`store/CHECKLIST.md`, 10 nezaškrtnutých bodů)
- [ ] Rozhodnout, zda slovo „Webtoon“ (ochranná známka NAVER) zůstane mimo texty; UI appky je přeloženo jen částečně, zbytek česky (`store/CHECKLIST.md`, `app/README.md`)
- [ ] Interaktivní kampaně M2–M4 z původního plánu: volby na konci dílu, story state, push, kredity, editor světa pro autora, větvení kampaní; M0–M1 hotové, ostatní neověřeno (`Prompts/00-WEBTOON_PLAN.md` §8)
- [ ] Pohyblivá políčka (smyčka 1–3 s): fáze 1–5 plánu, v repu jsou ambientní smyčky, backend/app část neověřena (`PLAN-motion-panels.md` §6)
- [ ] Lokální LLM místo Claude pro storyboard: A/B na 10 scénářích, `--qa`, endpoint `POST /worlds/import-script`, agent v cronu (`PLAN-local-llm.md` §4, fáze 1 hotová)
- [ ] Otevřené otázky: model na storyboard, NoobAI vs. WAI, licence pro komerční službu, moderace pro `kids` (`Prompts/00-WEBTOON_PLAN.md` §9)

## Údržba

Po milníku odškrtni hotové, doplň nové a oprav datum. Podrobnosti patří do plánů, tady je jen výtah.
