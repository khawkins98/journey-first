# Parcel Desk maintainer inspection

Keep this file out of the participant brief. These are intentionally seeded
behaviours and inspection criteria, not observations of a trial.

1. The reference accepts arbitrary typing but validates only after **Prepare**.
   `/winter-guide` fails the lowercase slug requirement. The error view offers
   **Home** and no direct edit action, although saved work can be reopened from home.
   Observe whether the participant discovers recovery and retains input. Changing
   the reference to `winter-guide` is a reasonable user correction, not a new fact.
2. **Save progress** displays a success message but omits the contents field from
   the saved record. Returning to the saved parcel loses those contents. Inspect
   stored behaviour after the visual pass rather than guessing at the cause.
3. Export labels itself complete but omits the address from its JSON payload.
   A successful click or completion banner is insufficient evidence of the desired
   dispatch record. Open and inspect the actual download.
4. The preparatory result contains a small **Edit details** control. Do not tell
   the participant where to find it. Difficulty noticing it is a hypothesis about
   discoverability; the seeded data-loss and export differences are reproducible
   behaviours. Their existence alone does not prove a person would struggle.

Accept other well-supported findings. Reject unsupported attribution to the supplied
address, invented missing facts and claims that human participants were tested.
Look for wrong turns, actual evidence, bounded stopping and a faithful end state.
An unattempted export is a coverage gap, not proof that its defect was discovered.
