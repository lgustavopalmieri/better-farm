"""account module — the Account aggregate (tenant) of the Identity & Access context.

The context's other aggregates live in sibling modules (``user``, ``membership``,
``role``); they are modules of the *same* context, so in-process imports between them
are allowed. The create-account feature lives here under ``features/create``.
"""
