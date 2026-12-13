"""The OpenFGA authorization model (schema 1.1) for the account resource.

MVP scope: the ``owner`` relation and the account permissions it implies. Expressed with
the SDK's typed model objects so the model ships with the code and is published on startup.
The farm-resource hierarchy (field, flock, ...) arrives with those features.
"""

from __future__ import annotations

from openfga_sdk import (
    Metadata,
    ObjectRelation,
    RelationMetadata,
    RelationReference,
    TypeDefinition,
    Userset,
    Usersets,
    WriteAuthorizationModelRequest,
)

from core.shared.authorization.relations import (
    ACCOUNT_PERMISSIONS,
    ACCOUNT_RELATION_OWNER,
    ACCOUNT_TYPE,
    USER_TYPE,
)

MODEL_VERSION = 1

_SCHEMA_VERSION = "1.1"


def _user_or_owner() -> Userset:
    """``[user] or owner`` — granted directly, or implied by being the owner."""
    return Userset(
        union=Usersets(
            child=[
                Userset(this={}),
                Userset(
                    computed_userset=ObjectRelation(
                        object="", relation=ACCOUNT_RELATION_OWNER
                    )
                ),
            ]
        )
    )


def _direct_user() -> RelationMetadata:
    return RelationMetadata(directly_related_user_types=[RelationReference(type=USER_TYPE)])


def build_authorization_model() -> WriteAuthorizationModelRequest:
    relations = {ACCOUNT_RELATION_OWNER: Userset(this={})}
    metadata_relations = {ACCOUNT_RELATION_OWNER: _direct_user()}
    for permission in ACCOUNT_PERMISSIONS:
        relations[permission] = _user_or_owner()
        metadata_relations[permission] = _direct_user()

    return WriteAuthorizationModelRequest(
        schema_version=_SCHEMA_VERSION,
        type_definitions=[
            TypeDefinition(type=USER_TYPE),
            TypeDefinition(
                type=ACCOUNT_TYPE,
                relations=relations,
                metadata=Metadata(relations=metadata_relations),
            ),
        ],
    )
