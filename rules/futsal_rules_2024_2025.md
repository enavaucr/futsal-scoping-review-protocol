# Futsal Regulatory Constraints for AI Video Analysis (FIFA Futsal Laws 2024–2025)

**Source:** Adapted from *Reglas de Juego del Futsal 2024–25 (ESP)* and the project bibliographic synthesis (`revision_bibliografica_futsal.docx`) for UCR Project `Pry01-135-2026`.

Unlike association football (11v11 on a 105×68 m pitch with a running clock), futsal imposes strict geometric, temporal, and disciplinary rules that directly govern computer vision pipelines, event taxonomies, and Expected Goals (xG) feature engineering.

## 1. Core Court & Match Parameters

| Parameter | Official Futsal Specification | Implication for AI Video & xG Pipeline |
| :--- | :--- | :--- |
| **Pitch dimensions** | 40 m × 20 m (international standard; 38–42 m × 20–25 m) | Homography calibration targets must map to 40×20 m coordinates (not 105×68 m). Spatial distances and shooting cones scale down drastically. |
| **Goal dimensions** | 3.00 m width × 2.00 m height | Narrower goal aperture relative to association football (7.32 m) makes unobstructed shooting-angle predictors (such as Hassani & Lotfi's 2023 *Kos Angle*) high-priority candidates for empirical validation on real futsal match video. |
| **Penalty area & marks** | 6 m arc penalty area; 6 m penalty mark; 10 m second penalty mark | Essential geometric keypoints for DLT homography and $\text{IoU}_{\text{seg}}$ verification (Breytenbach & Grobler, 2025). |
| **Players on court** | 5 per team (4 outfield + 1 goalkeeper) + up to 7 substitutes | Object detector sanity check: active count $\le 10$ players + 2 referees on court; goalkeeper must be an explicit visual class. |

## 2. Rule-to-Model Engineering Matrix

| Rule | Official Description | Implementation Rule in AI & Analytics Pipeline |
| :--- | :--- | :--- |
| **Effective playing time** | Two halves of **20 minutes of effective time**; clock stops whenever the ball is out of play, on fouls, or during stoppages. | Timestamps must track **effective match time**, not raw video elapsed time. Temporal segmentation uses **eight 5-minute blocks** (De Moraes et al., 2022) rather than 15-minute intervals. |
| **Timeouts (*Tiempo muerto*)** | 1 timeout per team per half (1 minute duration). | Register as an explicit tactical state/event (`timeout`) to segment tactical shifts and pause active tracking sequences. |
| **Yellow card** | Caution; 2 yellow cards equal 1 red card (expulsion). | Maintain per-player disciplinary counter linked to player ID. |
| **Red card (Expulsion)** | Sent-off player leaves; team plays 1 player down (4v5 / 3v4) for **2 effective minutes**, or earlier if the opponent scores. | Log dynamic numerical superiority/inferiority flag (`numerical_state`: 5v5, 5v4_red, 4v5_red) as a contextual feature in xG and possession models. |
| **Unlimited flying substitutions** | Substitutions occur on the fly without stopping play via substitution zones. | Requires robust **appearance-based re-identification (Re-ID)** and UKF/DIoU tracking (Na, 2026) to avoid ID switches across bench boundaries. |
| **6th accumulated foul** | Starting from the 6th accumulated foul per half, the opponent receives a **direct free kick without a wall** from the 10 m mark (or closer if fouled inside). | Maintain a real-time team foul counter per half (`accumulated_fouls_team`: 0–5, $\ge 6$). At the 5th foul, flag **criticality escalation** (Méndez-Domínguez et al., 2017); at $\ge 6$, classify shots as `direct_fk_no_wall` (distinct xG regime). |
| **Flying goalkeeper (*Portero-jugador*, 5v4)** | Goalkeeper crosses into attacking half as a 5th outfield attacker (often wearing an outfield/vest jersey) leaving the own goal unguarded. | Detect `flying_gk_active` when goalkeeper spatial coordinates leave the defensive penalty area into the attacking half; strongly modulates shot probability, open-goal counter-attack risk, and late-game scoring spikes (33.4% of goals in final period; De Moraes et al., 2022). |

## 3. Data Quality & Validation Guardrails
1. **Effective-clock synchronization:** Every video clip must include an offset/stoppage table mapping video frames to official effective match clock (`MM:SS`).
2. **Court-boundary clipping:** Detections projected outside the calibrated 40×20 m boundary (substitutes on the bench, coaches, spectators) must be filtered prior to tracking and passing-network construction.
3. **Goalkeeper class separation:** Because futsal goalkeepers perform 58% offensive and 42% defensive actions (Szwarc & Oszmaniec, 2020), the goalkeeper cannot be merged into the generic `Player` class.
