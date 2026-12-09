# Scientific Grounding: AI-Assisted Dutch Tutoring (A2 → B1)

## Goal

Accelerate practical spoken and written Dutch proficiency from A2 to B1 between weekly human tutoring sessions—without letting AI assistance create an illusion of competence that collapses when speaking or writing unaided.

The core bottleneck between weekly lessons is **active, high-signal retrieval and judgment**: passive re-reading feels productive, blocked exercises telegraph which rule to use, and unguarded AI chat hands out corrected sentences instead of building independent production.

## Proposed Approach

A structured tutoring workflow combining:
- **Real tutor lessons & *Code+ Deel 3*** as the curriculum ground truth (`road_to_B1/lesXX/`).
- **Worked → faded → interleaved worksheets** with ~30% spiral review (`process-lesson` skill).
- **Hints-first, 2-step coaching** in chat, voice notes, and worksheet reviews (`dutch-practice` skill).
- **Anki spaced retrieval (`Dutch Multi-Context` + `Cloze`)** with rotating 4–6 low-cue sentence pools per item, non-spoiling hints, and per-tag telemetry (`scripts/anki_sync.py inspect --by-tag`).
- **ShadowBox ("Kies & Leg uit")** decision-point judgment drills on recurring traps (`Aandachtspunten & Lastige Gevallen`).
- **Delayed, zero-hint "Zonder Hulp" checkpoints** (`road_to_B1/checkpoints/`) as the gate for marking sub-skills `beheerst` in `road_to_B1/index.docx`.

## Claims and Sources

Each claim has an ID. The verification status is in the last section.

### Compressing experience

- **C1.** Hoffman et al., *Accelerated Expertise* (2014), studies how to shorten time to proficiency in military and industry training. The authors recommend training on a library of difficult cases from real practice. The supporting evidence is mostly case studies, and the authors doubt that the highest levels of expertise can be accelerated.
  Source: Hoffman, R. R., Ward, P., Feltovich, P. J., DiBello, L., Fiore, S. M., & Andrews, D. H. (2014). *Accelerated Expertise: Training for High Proficiency in a Complex World*. Psychology Press. https://www.routledge.com/products/9780203797327
- **C2.** Klein's ShadowBox method trains judgment with scenarios. The scenario stops at decision points. The trainee ranks the options, writes the reason, and compares both with a panel of experts.
  Sources: Klein, G., Hintze, N., & Saab, D. (2013). Thinking inside the box: The ShadowBox method for cognitive skill development. *Proceedings of the 11th International Conference on Naturalistic Decision Making (NDM 2013)*. Arpège Science Publishing. Evaluation: Klein, G., & Borders, J. (2016). *Journal of Cognitive Engineering and Decision Making*, 10(3), 268–280. https://doi.org/10.1177/1555343416636515
- **C3.** Experts who describe a procedure from memory leave out many decisions. In one small study, surgeons who used free recall left out nearly 70% of the necessary decision steps. Cognitive task analysis recovers these decisions.
  Source: Clark, R. E., Pugh, C. M., Yates, K. A., Inaba, K., Green, D. J., & Sullivan, M. E. (2012). The use of cognitive task analysis to improve instructional descriptions of procedures. *Journal of Surgical Research*, 173(1), e37–e42. https://doi.org/10.1016/j.jss.2011.09.003
- **C4.** Skill grows from deliberate practice: targeted practice on specific weak points, with feedback. A large volume of normal work is less effective. The effect is smaller in professions than in music, sports and games.
  Sources: Ericsson, K. A., Krampe, R. T., & Tesch-Römer, C. (1993). The role of deliberate practice in the acquisition of expert performance. *Psychological Review*, 100(3), 363–406. https://doi.org/10.1037/0033-295X.100.3.363. Macnamara, B. N., Hambrick, D. Z., & Oswald, F. L. (2014). *Psychological Science*, 25(8), 1608–1618. https://doi.org/10.1177/0956797614535810

### Learning science

- **C5.** Retrieval practice (tests) gives better long-term retention than repeated study.
  Source: Roediger, H. L., & Karpicke, J. D. (2006). Test-enhanced learning: Taking memory tests improves long-term retention. *Psychological Science*, 17(3), 249–255. https://doi.org/10.1111/j.1467-9280.2006.01693.x
- **C6.** Interleaved practice of different problem types improves the ability to pick the correct method, compared with blocked practice. One week later, the mixed group scored 63% and the blocked group 20%.
  Source: Rohrer, D., & Taylor, K. (2007). The shuffling of mathematics problems improves learning. *Instructional Science*, 35(6), 481–498. https://doi.org/10.1007/s11251-007-9015-8
- **C7.** Novices learn better from worked examples than from unaided problem solving. Fading the worked steps helps the move to independent problem solving.
  Sources: Sweller, J., & Cooper, G. A. (1985). The use of worked examples as a substitute for problem solving in learning algebra. *Cognition and Instruction*, 2(1), 59–89. https://doi.org/10.1207/s1532690xci0201_3. Renkl, A., & Atkinson, R. K. (2003). Structuring the transition from example study to problem solving in cognitive skill acquisition: A cognitive load perspective. *Educational Psychologist*, 38(1), 15–22. https://doi.org/10.1207/S15326985EP3801_3
- **C15.** Memory retrieval depends on overlap with cues present during encoding (encoding specificity); repeating a word in a single frozen sentence binds recall to that surface phrase rather than the word itself.
  Source: Tulving, E., & Thomson, D. M. (1973). Encoding specificity and retrieval processes in episodic memory. *Psychological Review*, 80(5), 352–373. https://doi.org/10.1037/h0020071
- **C16.** Exposing adult learners to words across varied linguistic contexts produces better abstraction and generalization of word meaning than equivalent repetitions of the same context.
  Sources: Bolger, D. J., Balass, M., Landen, E., & Perfetti, C. A. (2008). Context variation and definitions in learning the meanings of words: An instance-based learning approach. *Discourse Processes*, 45(2), 122–159. https://doi.org/10.1080/01638530701792826. Pagán, A., & Nation, K. (2019). Learning words via reading: Contextual diversity, spacing, and retrieval effects in adults. *Cognitive Science*, 43(1), e12705. https://doi.org/10.1111/cogs.12705
- **C17.** Rich, informative sentence contexts aid immediate comprehension/guessing but can reduce retrieval effort and weaken long-term word retention compared with low-cue contexts that force active retrieval.
  Sources: van den Broek, G. S. E., Takashima, A., Segers, E., & Verhoeven, L. (2018). Contextual richness and word learning: Context enhances comprehension but retrieval enhances retention. *Language Learning*, 68(2), 546–585. https://doi.org/10.1111/lang.12285. Mondria, J.-A., & Wit-de Boer, M. (1991). The effects of contextual richness on the guessability and the retention of words in a foreign language. *Applied Linguistics*, 12(3), 249–267. https://doi.org/10.1093/applin/12.3.249

### AI tutoring

- **C8.** One-to-one tutoring with mastery learning improves results by about 2 standard deviations, compared with conventional classes. The figure comes from small studies. A later meta-analysis found a smaller effect for human tutoring, about 0.8 SD.
  Sources: Bloom, B. S. (1984). The 2 sigma problem. *Educational Researcher*, 13(6), 4–16. https://doi.org/10.3102/0013189X013006004. VanLehn, K. (2011). *Educational Psychologist*, 46(4), 197–221. https://doi.org/10.1080/00461520.2011.611369
- **C9.** An AI tutor built on teaching principles gave more than double the learning gains of an active-learning physics class (Harvard introductory physics, n=194), in less time (49 min median against a 60 min class).
  Source: Kestin, G., Miller, K., Klales, A., Milbourne, T., & Ponti, G. (2025). AI tutoring outperforms in-class active learning. *Scientific Reports*, 15, 17458. https://doi.org/10.1038/s41598-025-97652-6
- **C10.** Six weeks of after-school tutoring in Nigeria with Microsoft Copilot (GPT-4), guided by teachers, gave 0.31 SD on a combined test. The gain in English, the main outcome, was 0.23 SD.
  Source (working paper, not peer reviewed): De Simone, M. E., Tiberti, F., Barron Rodriguez, M., Manolio, F., Mosuro, W., & Dikoru, E. J. (2025). *From chalkboards to chatbots: Evaluating the impact of generative AI on learning outcomes in Nigeria*. World Bank Policy Research Working Paper 11125. https://econpapers.repec.org/RePEc:wbk:wbrwps:11125
- **C11.** High school math students in Turkey with plain GPT-4 did 48% better during practice and 17% worse on an exam without AI. A tutor version that gave hints instead of answers largely removed the harm.
  Source: Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö., & Mariman, R. (2025). Generative AI without guardrails can harm learning: Evidence from high school mathematics. *PNAS*, 122(26), e2422633122. https://doi.org/10.1073/pnas.2422633122
- **C12.** Developers who learned a new library with AI help scored 17 percentage points lower on a comprehension quiz (50% against 67%). In a small qualitative analysis, developers who asked the AI conceptual questions scored higher than developers who delegated the code.
  Source (preprint): Shen, J. H., & Tamkin, A. (2026). How AI assistance impacts the formation of coding skills. Anthropic. arXiv:2601.20245. https://www.anthropic.com/research/AI-assistance-coding-skills
- **C13.** In a self-report survey of 319 knowledge workers, higher confidence in GenAI correlated with less critical thinking.
  Source: Lee, H.-P., Sarkar, A., Tankelevitch, L., Drosos, I., Rintel, S., Banks, R., & Wilson, N. (2025). The impact of generative AI on critical thinking: Self-reported reductions in cognitive effort and confidence effects from a survey of knowledge workers. *CHI '25*, 1–22. https://doi.org/10.1145/3706598.3713778
- **C14.** LearnLM lists five tutor principles: active learning, managing cognitive load, adapting to the learner, curiosity and metacognition. Khanmigo gives hints and next steps but not answers, and keeps the learner at the edge of what they know.
  Sources (LearnLM is a preprint): Jurenka, I., Kunesch, M., McKee, K. R., et al. (2024). Towards responsible development of generative AI for education: An evaluation-driven approach. arXiv:2407.12687. https://arxiv.org/abs/2407.12687. DiCerbo, K. (2024). How we built AI tutoring tools. Khan Academy Blog. https://blog.khanacademy.org/how-we-built-ai-tutoring-tools

## Design Rules Applied in This Repository

| # | Design rule | Grounding | Where implemented |
| --- | --- | --- | --- |
| 1 | **Attempt before feedback:** Complete worksheets, checkpoints, and prompts (with non-spoiling Anki Cloze hints) before seeing the answer. | C5, C11, C12 | `AGENTS.md`, `process-lesson`, `dutch-practice` |
| 2 | **Hints-first, 2-step correction:** Point to the error or give a concise Dutch decision hint first; reveal the full natural sentence only after a second attempt (or on request). | C11, C14 | `AGENTS.md`, `dutch-practice`, `live_voice_prompt.docx` |
| 3 | **Explicit decision steps grounded in real materials:** Extract compact *"Hoe kies je?"* checklists from the human tutor's weekly notes and *Code+ Deel 3* keys rather than vague textbook summaries. | C3 | `process-lesson` (`overzicht_*.docx`) |
| 4 | **Granular mastery tracking + review telemetry:** Track decision-level sub-skills (`nieuw` → `met hulp` → `zelfstandig` → `beheerst`) and inspect Anki mastery per grammar tag. | C4, C8 | `road_to_B1/index.docx`, `scripts/anki_sync.py inspect --by-tag` |
| 5 | **Interleaving + ~30% spiral review:** Mix new structures blindly with prior lessons, watchlist traps, and weak Anki tags (no rule headers or tense labels in the mixed section). | C5, C6 | `process-lesson`, `dutch-practice` |
| 6 | **Worked → faded → independent scaffolding:** Open new grammar worksheets with 1–2 solved examples showing decision steps, fade to partial prompts, then move to unaided mixed production without word banks. | C7, C14 | `process-lesson` (`oefening_*.docx`) |
| 7 | **ShadowBox ("Kies & Leg uit") on tricky cases:** Curate real recurring traps (`Aandachtspunten & Lastige Gevallen`) into 3-option scenarios where the learner picks/ranks and explains *waarom* in Dutch. | C1, C2 | `process-lesson`, `dutch-practice`, `oefening_kies_en_leg_uit.docx` |
| 8 | **Lightweight confidence calibration (`?`):** Mark uncertain answers with `?` so unmarked errors (fossilization risks) and lucky guesses are prioritized for Anki and spiral review. *(Kept minimal given weaker evidence.)* | C13 *(weak: correlational self-reports)* | `AGENTS.md`, worksheets & checkpoints |
| 9 | **Held-out unaided verification:** Gate `beheerst` on delayed, zero-hint **"Zonder Hulp" checkpoints** covering unseen items from 1–3 weeks earlier. | C11, C12 | `road_to_B1/checkpoints/`, `dutch-practice`, `road_to_B1/index.docx` |
| 10 | **Item-level rotating low-cue contexts:** Use `Dutch Multi-Context` notes (1 card per item rotating across 4–6 short, low-cue sentences without consecutive repeats) so FSRS tracks the item rather than a memorized carrier phrase. | C5, C15, C16, C17 | `scripts/anki_sync.py` (`Dutch Multi-Context`), `AGENTS.md`, `process-lesson` |

## Limits of the Evidence

- Most cited studies (C6, C7, C9, C11, C12) evaluate math, physics, or programming rather than adult second-language acquisition; only C10 reports an English-language outcome (in a school-age working paper).
- C1 and C2 rest mostly on case studies. C3 and C12 come from small samples.
- C10, C12, and C14 (LearnLM) are working papers or preprints.
- C13 is correlational self-report data, so confidence tracking (`?`) is kept intentionally ultra-lightweight.
- Because of these limits, this workspace relies most heavily on well-replicated mechanisms (retrieval, interleaving, worked-to-faded examples, hints-first coaching, delayed unaided checkpoints) and treats lighter-evidence additions (ShadowBox scenarios, `?` flags) as practical experiments to evaluate over time.

## Verification Status

Each claim was verified against its primary source on 2026-12-01 (with additional spot-checks on C3 and C12):

| ID | Verdict | Note |
| --- | --- | --- |
| C1 | Corrected | Recommends case libraries; evidence is qualitative. |
| C2 | Confirmed | Added venue and 2016 evaluation; trainee ranks options and writes reasoning. |
| C3 | Corrected | 70% figure comes from Clark et al. (2012). |
| C4 | Confirmed | Includes Macnamara et al. (2014) caveat for professions. |
| C5 | Confirmed | Roediger & Karpicke (2006). |
| C6 | Confirmed | Rohrer & Taylor (2007), 63% vs. 20% one week later. |
| C7 | Confirmed | Sweller & Cooper (1985); Renkl & Atkinson (2003). |
| C8 | Confirmed | Includes VanLehn (2011) caveat (~0.8 SD figure pending direct primary check). |
| C9 | Confirmed | Kestin et al. (2025), n=194, 49 min median vs. 60 min class. |
| C10 | Corrected | Copilot with teacher guidance; English gain 0.23 SD; working paper. |
| C11 | Confirmed | Bastani et al. (2025), PNAS, Turkish high school math. |
| C12 | Corrected | 17 percentage points (50% vs. 67%); subgroup analysis from small groups; preprint. |
| C13 | Corrected | Self-reported and correlational (CHI '25). |
| C14 | Corrected | Khan Academy blog post + LearnLM preprint. |
| C15 | Confirmed | Tulving & Thomson (1973), *Psychological Review*. |
| C16 | Confirmed | Bolger et al. (2008), *Discourse Processes*; Pagán & Nation (2019), *Cognitive Science* (adults). |
| C17 | Confirmed | van den Broek et al. (2018), *Language Learning*; Mondria & Wit-de Boer (1991), *Applied Linguistics*. |
