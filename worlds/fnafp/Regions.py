from typing import Dict, List, NamedTuple

class FNafPRegionData(NamedTuple):
    connecting_regions: List[str] = []

region_data_table: Dict[str, FNafPRegionData] = {
    "Menu": FNafPRegionData(["FNaF1", "FNaF2", "FNaF3", "FNaF4", "FNaFSL"]),
    "FNaF1": FNafPRegionData(),
    "FNaF2": FNafPRegionData(),
    "FNaF3": FNafPRegionData(),
    "FNaF4": FNafPRegionData(),
    "FNaFSL": FNafPRegionData()
}