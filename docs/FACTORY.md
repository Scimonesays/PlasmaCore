# Factory demonstration

Genesis contains three enabled machines and 100 resources. A production tick adds 10 resources per enabled machine and 5 per enabled robot. A fault advances the tick without production. Spawn and enable/disable actions create snapshots without advancing the tick. Invalid or redundant actions create no history.

IDs are branch local and the registry supports 64 entities. Rewinding and taking an action preserves the original future. Replay reconstructs the selected branch from genesis and its recorded actions.
