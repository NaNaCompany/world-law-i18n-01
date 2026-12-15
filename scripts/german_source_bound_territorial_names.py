"""Dispatch eight explicitly reviewed immutable German source sets; original two-set, four-set and six-set dispatch functions are unchanged. No general name/text exception."""
def dispatch(first,second,source,mapping,lang,values):
 assert not set(first.BIND)&set(second.BIND)
 ID=mapping['sourceId']
 if ID in first.BIND:return first.preserved_proper_names(source,mapping,lang,values)
 if ID in second.BIND:return second.preserved_proper_names(source,mapping,lang,values)
 assert not any(mapping.get('preservedTerritorialProperNameChecks',{}).values())
 return {}

def dispatch_four(first,second,third,fourth,source,mapping,lang,values):
 sets=[set(module.BIND) for module in (first,second,third,fourth)]
 assert all(not sets[a]&sets[b] for a in range(4) for b in range(a+1,4))
 ID=mapping['sourceId']
 if ID in third.BIND:return third.preserved_proper_names(source,mapping,lang,values)
 if ID in fourth.BIND:return fourth.preserved_proper_names(source,mapping,lang,values)
 return dispatch(first,second,source,mapping,lang,values)

def dispatch_six(first,second,third,fourth,fifth,sixth,source,mapping,lang,values):
 sets=[set(module.BIND) for module in (first,second,third,fourth,fifth,sixth)]
 assert all(not sets[a]&sets[b] for a in range(6) for b in range(a+1,6))
 ID=mapping['sourceId']
 if ID in fifth.BIND:return fifth.preserved_proper_names(source,mapping,lang,values)
 if ID in sixth.BIND:return sixth.preserved_proper_names(source,mapping,lang,values)
 return dispatch_four(first,second,third,fourth,source,mapping,lang,values)

def dispatch_eight(first,second,third,fourth,fifth,sixth,seventh,eighth,source,mapping,lang,values):
 sets=[set(module.BIND) for module in (first,second,third,fourth,fifth,sixth,seventh,eighth)]
 assert all(not sets[a]&sets[b] for a in range(8) for b in range(a+1,8))
 ID=mapping['sourceId']
 if ID in seventh.BIND:return seventh.preserved_proper_names(source,mapping,lang,values)
 if ID in eighth.BIND:return eighth.preserved_proper_names(source,mapping,lang,values)
 return dispatch_six(first,second,third,fourth,fifth,sixth,source,mapping,lang,values)

def preserved_proper_names(source,mapping,lang,values):
 import german_twenty_four_maintenance_liability_review as first
 import german_twenty_four_trade_authority_review as second
 import german_twenty_four_marks_social_review as third
 import german_twenty_four_rates_reciprocity_review as fourth
 import german_twenty_four_proof_authority_review as fifth
 import german_twenty_four_approval_transition_review as sixth
 import german_twenty_four_maintenance_transition_review as seventh
 import german_twenty_four_historical_approval_review as eighth
 import german_twenty_four_reciprocity_scope_review as ninth
 import german_twenty_four_publication_designation_scope_review as tenth
 import german_twenty_four_conditions_continuity_scope_review as eleventh
 import german_twenty_four_treasury_procedure_scope_review as twelfth
 import german_twenty_four_administration_transition_scope_review as thirteenth
 import german_twenty_four_marks_delegation_scope_review as fourteenth
 import german_twenty_four_financial_temporal_scope_review as fifteenth
 import german_twenty_four_income_portfolio_compensation_scope_review as sixteenth
 import german_twenty_four_competence_reciprocity_status_scope_review as seventeenth
 import german_twenty_four_jurisdiction_conditions_appointments_scope_review as eighteenth
 import german_twenty_four_training_treaties_financial_scope_review as nineteenth
 return dispatch_nineteen(first,second,third,fourth,fifth,sixth,seventh,eighth,ninth,tenth,eleventh,twelfth,thirteenth,fourteenth,fifteenth,sixteenth,seventeenth,eighteenth,nineteenth,source,mapping,lang,values)

def dispatch_ten(first,second,third,fourth,fifth,sixth,seventh,eighth,ninth,tenth,source,mapping,lang,values):
 modules=(first,second,third,fourth,fifth,sixth,seventh,eighth,ninth,tenth)
 sets=[set(module.BIND) for module in modules]
 assert all(not sets[a]&sets[b] for a in range(10) for b in range(a+1,10))
 ID=mapping['sourceId']
 if ID in ninth.BIND:return ninth.preserved_proper_names(source,mapping,lang,values)
 if ID in tenth.BIND:return tenth.preserved_proper_names(source,mapping,lang,values)
 return dispatch_eight(first,second,third,fourth,fifth,sixth,seventh,eighth,source,mapping,lang,values)

def dispatch_twelve(first,second,third,fourth,fifth,sixth,seventh,eighth,ninth,tenth,eleventh,twelfth,source,mapping,lang,values):
 modules=(first,second,third,fourth,fifth,sixth,seventh,eighth,ninth,tenth,eleventh,twelfth)
 sets=[set(module.BIND) for module in modules]
 assert all(not sets[a]&sets[b] for a in range(12) for b in range(a+1,12))
 ID=mapping['sourceId']
 if ID in eleventh.BIND:return eleventh.preserved_proper_names(source,mapping,lang,values)
 if ID in twelfth.BIND:return twelfth.preserved_proper_names(source,mapping,lang,values)
 return dispatch_ten(first,second,third,fourth,fifth,sixth,seventh,eighth,ninth,tenth,source,mapping,lang,values)

def dispatch_fourteen(first,second,third,fourth,fifth,sixth,seventh,eighth,ninth,tenth,eleventh,twelfth,thirteenth,fourteenth,source,mapping,lang,values):
 modules=(first,second,third,fourth,fifth,sixth,seventh,eighth,ninth,tenth,eleventh,twelfth,thirteenth,fourteenth)
 sets=[set(module.BIND) for module in modules]
 assert all(not sets[a]&sets[b] for a in range(14) for b in range(a+1,14))
 ID=mapping['sourceId']
 if ID in thirteenth.BIND:return thirteenth.preserved_proper_names(source,mapping,lang,values)
 if ID in fourteenth.BIND:return fourteenth.preserved_proper_names(source,mapping,lang,values)
 return dispatch_twelve(first,second,third,fourth,fifth,sixth,seventh,eighth,ninth,tenth,eleventh,twelfth,source,mapping,lang,values)

def dispatch_sixteen(first,second,third,fourth,fifth,sixth,seventh,eighth,ninth,tenth,eleventh,twelfth,thirteenth,fourteenth,fifteenth,sixteenth,source,mapping,lang,values):
 modules=(first,second,third,fourth,fifth,sixth,seventh,eighth,ninth,tenth,eleventh,twelfth,thirteenth,fourteenth,fifteenth,sixteenth)
 sets=[set(module.BIND) for module in modules]
 assert all(not sets[a]&sets[b] for a in range(16) for b in range(a+1,16))
 ID=mapping['sourceId']
 if ID in fifteenth.BIND:return fifteenth.preserved_proper_names(source,mapping,lang,values)
 if ID in sixteenth.BIND:return sixteenth.preserved_proper_names(source,mapping,lang,values)
 return dispatch_fourteen(first,second,third,fourth,fifth,sixth,seventh,eighth,ninth,tenth,eleventh,twelfth,thirteenth,fourteenth,source,mapping,lang,values)

def dispatch_nineteen(first,second,third,fourth,fifth,sixth,seventh,eighth,ninth,tenth,eleventh,twelfth,thirteenth,fourteenth,fifteenth,sixteenth,seventeenth,eighteenth,nineteenth,source,mapping,lang,values):
 modules=(first,second,third,fourth,fifth,sixth,seventh,eighth,ninth,tenth,eleventh,twelfth,thirteenth,fourteenth,fifteenth,sixteenth,seventeenth,eighteenth,nineteenth)
 sets=[set(module.BIND) for module in modules]
 assert all(not sets[a]&sets[b] for a in range(19) for b in range(a+1,19))
 ID=mapping['sourceId']
 if ID in seventeenth.BIND:return seventeenth.preserved_proper_names(source,mapping,lang,values)
 if ID in eighteenth.BIND:return eighteenth.preserved_proper_names(source,mapping,lang,values)
 if ID in nineteenth.BIND:return nineteenth.preserved_proper_names(source,mapping,lang,values)
 return dispatch_sixteen(first,second,third,fourth,fifth,sixth,seventh,eighth,ninth,tenth,eleventh,twelfth,thirteenth,fourteenth,fifteenth,sixteenth,source,mapping,lang,values)
