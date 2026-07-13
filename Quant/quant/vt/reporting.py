"""Numpy VT result -> tidy pandas DataFrame, for human-readable diagnostics
and tests. The only other module besides quant.vt.loaders that touches
pandas -- kept out of the core computation path entirely.
"""
import dataclasses

import pandas


def to_frame(result) -> pandas.DataFrame:
    fields = {f.name: getattr(result, f.name) for f in dataclasses.fields(result)}
    dates = pandas.to_datetime(fields.pop('dates'))
    return pandas.DataFrame(fields, index=dates).rename_axis('date')
