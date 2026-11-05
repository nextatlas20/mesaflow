"""Record schema helpers."""


def coerce_int(value):
    return int(value)


def coerce_float(value):
    return float(value)


def validate_record(record, schema):
    """Apply the caster for every declared field and return the record."""
    for field_name, caster in schema.items():
        record[field_name] = caster(record[field_name])
    return record


def validate_records(records, schema):
    """Validate a batch of records, returning the transformed list."""
    return [validate_record(dict(record), schema) for record in records]
