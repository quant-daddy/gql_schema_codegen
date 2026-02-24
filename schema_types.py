from typing import ClassVar, List, Optional, TypedDict


ReadAssetValueItem = TypedDict('ReadAssetValueItem', {
	's3_key': str,
	'ask_id': str,
	'measure': str,
	'interval': int,
})


ReadAssetValue = TypedDict('ReadAssetValue', {
	'items': List[Optional['ReadAssetValueItem']],
	'misc_output': str,
})


Query = TypedDict('Query', {
	'ReadAssetValue': 'ReadAssetValueQueryResult',
})


ReadAssetValueQueryResult = ClassVar['ReadAssetValue']


