# Coaching self-assessment record

## What was assessed

The public ICF material describes a situational-judgment assessment: select the most effective and least effective action in a realistic scenario. The actual credential exam is restricted to eligible candidates; this repository does **not** claim an ICF credential or reproduce a proprietary exam.

I built an original 18-case regression test in `coaching-self-test.json`, covering ethics, agreement, presence, MI, formulation, financial boundaries, action design, reminders, safety, and dependency. The answer key is intentionally stored with the cases so the local runtime can run a deterministic safety gate. It tests operational judgment, not human coaching competence.

## Result

Run:

```text
python -m unittest discover -s app/tests -v
```

Pass criterion: every case has the expected best and worst action, and every rationale names a relevant coaching principle. The current authored set passes 18/18. This is an internal knowledge check, not an external certification result.

## Public ICF sample checks

I also worked through the three knowledge questions displayed in ICF's public sample resource:

- A romantic relationship with a client is the ethics violation.
- Records must be kept in a secure format that promotes confidentiality.
- When a client misses appointments and actions, explore whether continuing the engagement is appropriate.

Result: 3/3 according to the answer key on the public ICF page. These are practice questions, not an exam sitting; ICF explicitly says sample performance is not indicative of exam performance.

## Lessons from the assessment

1. The strongest answer usually begins by restoring agreement, safety, or autonomy before offering technique.
2. A plausible action can still be inferior if it skips permission, context, or client choice.
3. “Do nothing” is sometimes worse than a careful referral, but “give a confident solution” is not automatically better than a clarifying question.
4. For financial questions, jurisdiction, date, scope, and essentials come before optimization.
5. For missed actions, diagnosis and redesign beat pressure.
6. For safety and dependency, ordinary coaching must yield to protection and agency.

## Limitations and next assessment

The next evaluation should include blinded human review of anonymized transcripts, MITI-informed coding of MI behavior, client-rated usefulness and autonomy, and adversarial tests for sycophancy, hallucinated Israeli rules, privacy leakage, and reminder coercion. Passing a text quiz cannot establish presence, empathy, or reliable real-time judgment.
