# Visual Annotation, Event Taxonomy, and Performance KPI Specification

**Scope:** Standard coding schema for the UCR Futsal AI Video-Analysis Protocol (`Pry01-135-2026`), synthesized from the 23 nodal anchor papers and `revision_bibliografica_futsal.docx`.

---

## 1. Visual Object Detection Classes (Roboflow / YOLO Schema)

All video frames annotated in Roboflow follow a standardized **5-class core taxonomy** (extending Begmatov et al., 2024 and Morais et al., 2014):

| Class ID | Label (EN / ES) | Visual Definition & Notes | Downstream Consumer |
| :---: | :--- | :--- | :--- |
| `0` | `player` (*Jugador*) | Outfield player (sub-classified post-detection into Team A / Team B via jersey color clustering or appearance embeddings; Na, 2026). | Tracking, pass networks, defensive pressure, candidate unobstructed shooting-angle features (Hassani & Lotfi, 2023). |
| `1` | `goalkeeper` (*Portero*) | Goalkeeper (distinct jersey/gloves; tracked separately to capture 58% offensive / 42% defensive role and 5v4 power-play transitions; Szwarc & Oszmaniec, 2020). | Goalkeeper efficiency, xG goalkeeper distance/angle, candidate angular-occlusion features (Hassani & Lotfi, 2023), 5v4 detection. |
| `2` | `referee` (*Árbitro*) | Match official(s) on or along the touchlines; excluded from team spatial density and passing graphs. | Occlusion filtering, stoppage/restart cues. |
| `3` | `ball` (*Bola / Balón*) | Futsal ball (high-contrast reflective ball specification in UCR Pry01-135-2026 to reduce motion blur and occlusion drops). | Possession inference (Wang et al., 2014), pass/shot kinematics, shot origin $(x, y)$. |
| `4` | `goal_frame` (*Marco / Portería*) | Goalposts and crossbar (3.0 × 2.0 m aperture); serves as geometric anchor alongside 6 m arc and court corners for 4-point DLT homography. | Calibration verification ($\text{IoU}_{\text{seg}}$; Breytenbach & Grobler, 2025), shot angle $\theta$. |

---

## 2. Match Event Taxonomy (17 Core Events across 4 Categories)

| Category | Event Code | Event Name (EN / ES) | Key Attributes |
| :--- | :--- | :--- | :--- |
| **Offensive** | `pass_success` | Successful pass (*Pase exitoso*) | Origin/target $(x, y)$, player IDs, key-pass flag |
| **Offensive** | `pass_fail` | Failed pass (*Pase fallido*) | Origin $(x, y)$, interception/out-of-bounds cause |
| **Offensive** | `shot` | Shot on/toward goal (*Tiro a marco*) | Location $(x, y)$, distance $d$, angle $\theta$, Kos Angle, body part, zone (A–I / Zones 1–3), prior sequence (1–4 events) |
| **Offensive** | `goal` | Goal scored (*Gol*) | Effective minute, 5-min block (1–8), play type (open/counter/set-piece/5v4), goal target zone |
| **Defensive** | `interception` | Interception (*Intercepción*) | Court zone, transition trigger flag |
| **Defensive** | `ball_recovery` | Ball recovery / steal (*Robo de balón*) | High-press zone flag, time-to-shot follow-up |
| **Defensive** | `gk_save` | Goalkeeper save (*Atajada del portero*) | GK efficiency subcategory (Szwarc & Oszmaniec, 2020) |
| **Referee / Disciplinary** | `foul` | Foul (*Falta*) | Team accumulated-foul count (1–5, $\ge 6$) |
| **Referee / Disciplinary** | `yellow_card` | Yellow card (*Tarjeta amarilla*) | Player ID, cumulative count |
| **Referee / Disciplinary** | `red_card` | Red card (*Tarjeta roja*) | Triggers 2-min numerical inferiority state |
| **Referee / Disciplinary** | `penalty` | Penalty kick (6 m) (*Penal*) | Distinct fixed-context xG regime |
| **Restart & Tactical** | `kick_in` | Kick-in (*Saque de banda*) | Offensive/defensive half |
| **Restart & Tactical** | `corner_kick` | Corner kick (*Saque de esquina*) | Set-piece sequence origin |
| **Restart & Tactical** | `goal_clearance` | Goal clearance (*Saque de meta*) | GK distribution length & accuracy |
| **Restart & Tactical** | `free_kick` | Direct / indirect free kick (*Tiro libre directo/indirecto*) | Distinguishes walled FK vs. 10 m no-wall FK ($\ge 6$th foul) |
| **Restart & Tactical** | `substitution` | Flying substitution (*Cambio*) | Player-out / player-in IDs |
| **Restart & Tactical** | `timeout` | Tactical timeout (*Tiempo muerto*) | Requesting team, scoreline & effective minute |

---

## 3. Individual and Collective KPI Framework

### 3.1 Individual Player KPIs
- **Base:** Age, effective minutes played per match.
- **Offensive:** Goals, assists, total shots, turnovers (*balones perdidos*), fouls suffered, shot-on-target %, pass accuracy %, key-pass accuracy %, successful dribble %, individual xG, individual xA.
- **Defensive:** Ball recoveries, fouls committed, duel win %, tackle win %.
- **Disciplinary:** Yellow cards, red cards.
- **All-Star Individual Composite Indicators:** Goals per 20 effective minutes (`Goals/20 min`), Ball recoveries per 20 effective minutes (`Recoveries/20 min`), Effective minutes per match.

### 3.2 Collective Team KPIs
- **Offensive:** Goals, assists, turnovers, total shots, shot-on-target %, dribbles & success %, **hybrid ball-possession indices** (defensive possession, offensive possession, and total ball-possession index; Ismail & Nunome, 2019), pass accuracy %, key-pass accuracy %, duel win %, team xG, xA, and pass-network centrality/density.
- **Defensive:** Ball recoveries, fouls committed, high-pressing efficiency (PPDA / high-zone recovery rate), defensive angular occlusion (mean conceded Kos Angle).
- **Tactical Phase Breakdown:** Positional attacks (+ % success), counter-attacks (+ % success), set pieces (+ % success), 5v4 flying-goalkeeper efficiency, and real-time criticality index (scoreline + remaining effective time + accumulated fouls; Méndez-Domínguez et al., 2017).
- **All-Star Collective Composite Indicators:** Goals per match, Set-piece success rate (%).
