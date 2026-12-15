"""Dispatch only two explicitly reviewed immutable German source sets. No general name/text exception."""
def dispatch(first,second,source,mapping,lang,values):
 assert not set(first.BIND)&set(second.BIND)
 ID=mapping['sourceId']
 if ID in first.BIND:return first.preserved_proper_names(source,mapping,lang,values)
 if ID in second.BIND:return second.preserved_proper_names(source,mapping,lang,values)
 assert not any(mapping.get('preservedTerritorialProperNameChecks',{}).values())
 return {}

def preserved_proper_names(source,mapping,lang,values):
 import german_twenty_four_maintenance_liability_review as first
 import german_twenty_four_trade_authority_review as second
 return dispatch(first,second,source,mapping,lang,values)
