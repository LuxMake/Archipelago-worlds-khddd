#Regions
from typing import Dict, List, NamedTuple, Optional
from BaseClasses import MultiWorld, Region, Entrance
from .Locations import KHDDDLocation, location_data_table, event_location_table, KHDDDLocationData, get_locations_by_region
from .Items import KHDDDItem, SPIRITLIST


class KHDDDRegionData(NamedTuple):
    locations: Optional[List[str]]
    region_exits: Optional[List[str]]

#Initialize data table
region_data_table: Dict[str, KHDDDRegionData] = {}

def set_region_table():
    global region_data_table
    region_data_table = {
        "World": KHDDDRegionData(None ,["Destiny Islands"]),

        "Destiny Islands": KHDDDRegionData([], ["Overworld"]),

        "Overworld": KHDDDRegionData([], ["World Map [Sora]", 
                                          "World Map [Riku]", 
                                          "Levels", 
                                          "Link Boards"]),

        "World Map [Sora]": KHDDDRegionData([], ["Traverse Town [Sora]", 
                                                 "La Cite des Cloches [Sora]", 
                                                 "The Grid [Sora]", 
                                                 "Prankster's Paradise [Sora]", 
                                                 "Country of the Musketeers [Sora]",
                                                 "Symphony of Sorcery [Sora]", 
                                                 "The World That Never Was [Sora]"]
                                            ),
        "World Map [Riku]": KHDDDRegionData([], ["Traverse Town [Riku]", 
                                                 "La Cite des Cloches [Riku]", 
                                                 "The Grid [Riku]", 
                                                 "Prankster's Paradise [Riku]", 
                                                 "Country of the Musketeers [Riku]", 
                                                 "Symphony of Sorcery [Riku]", 
                                                 "The World That Never Was [Riku]"]
                                            ),

        "Link Boards": KHDDDRegionData([], []),

        "Levels": KHDDDRegionData([], []),

        "Traverse Town [Sora]": KHDDDRegionData([],["Traverse Town Plaza [Sora]"]),
        "Traverse Town Plaza [Sora]": KHDDDRegionData([],["Traverse Town 2 [Sora]"]),
        "La Cite des Cloches [Sora]": KHDDDRegionData([],[]),
        "The Grid [Sora]": KHDDDRegionData([],["The Grid Throughput [Sora]"]),
        "The Grid Throughput [Sora]": KHDDDRegionData([],[]),
        "Prankster's Paradise [Sora]": KHDDDRegionData([],[]),
        "Country of the Musketeers [Sora]": KHDDDRegionData([],[]),
        "Symphony of Sorcery [Sora]": KHDDDRegionData([],[]),
        "The World That Never Was [Sora]": KHDDDRegionData([],[]),
        "Traverse Town 2 [Sora]": KHDDDRegionData([],[]),

        "Traverse Town [Riku]": KHDDDRegionData([],["Traverse Town 2 [Riku]"]),
        "La Cite des Cloches [Riku]": KHDDDRegionData([],[]),
        "The Grid [Riku]": KHDDDRegionData([],["The Grid City [Riku]", "The Grid Solar Sailer [Riku]"]),
        "The Grid City [Riku]": KHDDDRegionData([],[]),
        "The Grid Solar Sailer [Riku]": KHDDDRegionData([],[]),
        "Prankster's Paradise [Riku]": KHDDDRegionData([],[]),
        "Country of the Musketeers [Riku]": KHDDDRegionData([],["Country of the Musketeers Green Room [Riku]"]),
        "Country of the Musketeers Green Room [Riku]": KHDDDRegionData([],[]),
        "Symphony of Sorcery [Riku]": KHDDDRegionData([],["Symphony of Sorcery Golden Wood [Riku]"]),
        "Symphony of Sorcery Golden Wood [Riku]": KHDDDRegionData([],["Symphony of Sorcery Snowgleam Wood [Riku]"]),
        "Symphony of Sorcery Snowgleam Wood [Riku]": KHDDDRegionData([],[]),
        "The World That Never Was [Riku]": KHDDDRegionData([],[]),
        "Traverse Town 2 [Riku]": KHDDDRegionData([],[]),
}

def create_regions(multiworld: MultiWorld, player: int, options, khdddworld):
    #Attach locations to regions
    set_region_table() #Reset locations from prior DDD gens

    for name, data in location_data_table.items():

        # Skip DI locations
        if data.region == "Destiny Islands" and not options.play_destiny_islands or options.character > 1 and data.region == "Destiny Islands":
            continue

        #Exclude nodes on vanilla seeds
        if name.find("Node") > -1 and options.link_board_sanity == 2:
            continue

        # Skip character-specific locations
        if name.find("Superbosses") == -1:
            if options.character == 1 and name.find("Sora") == -1 or options.character == 2 and name.find("Riku") == -1:
                if name.find("Node") == -1: #Link board nodes do not specify character
                    continue
                else: #Determine if node is in the pool
                    spirit_name = name[:-8]
                    if SPIRITLIST[spirit_name] not in khdddworld.ids_for_gates:
                        continue

            if options.character == 0: #Still have to exclude nodes in duo-character seeds
                if name.find("Node") > -1:
                    spirit_name = name[:-8]
                    if SPIRITLIST[spirit_name] not in khdddworld.ids_for_gates:
                        continue

        # Skip AVN is not needed
        if name.find("Ventus") > -1 and not options.armored_ventus_nightmare or options.goal == 1 and name.find("Ventus") > -1:
            continue

        # The Superbosses goal forces every superboss check on
        if options.goal != 1:
            if is_location_superboss(name) and not options.superbosses:
                continue
            if name.find("All Superbosses Defeated") > -1:
                continue

        # Skip all emblems found location if no emblems are in the pool
        if name.find("Lucky Emblems") > -1 and options.emblem_reqs == 0 and options.goal != 2:
            continue

        # Skip YX if goal is not final boss
        if name.find("Young Xehanort Defeated") > -1 and options.goal == 1:
            continue

        #Skip Lord Kyroo if disabled
        if name.find("Lord Kyroo") > -1 and data.category != "Board" and not options.lord_kyroo:
            continue

        #Skip Levels if Vanilla Stats are enabled
        if name.find("Level") > -1 and options.stats_on_levels == 3:
            continue

        if not name in region_data_table[data.region].locations:
            region_data_table[data.region].locations.append(name)

    #Set up the regions
    for name, data in region_data_table.items():
        multiworld.regions.append(create_region(multiworld, player, name, data, options))

    characters = {0: ("Sora", "Riku"), 1: ("Sora",), 2: ("Riku",)}[int(options.character)]
    for name, data in event_location_table.items():
        character = "Sora" if name.endswith("[Sora]") else "Riku"
        if character in characters:
            multiworld.get_region(data.region, player).add_event(
                name, f"Worlds Beaten [{character}]", location_type=KHDDDLocation, item_type=KHDDDItem)

    #Set up entrances

    multiworld.get_entrance("Destiny Islands", player).connect(
        multiworld.get_region("Destiny Islands", player))
    multiworld.get_entrance("Overworld", player).connect(
        multiworld.get_region("Overworld", player))
    multiworld.get_entrance("Link Boards", player).connect(
        multiworld.get_region("Link Boards", player))
    multiworld.get_entrance("Levels", player).connect(
        multiworld.get_region("Levels", player))

    multiworld.get_entrance("Traverse Town [Sora]", player).connect(
        multiworld.get_region("Traverse Town [Sora]", player))
    multiworld.get_entrance("Traverse Town Plaza [Sora]", player).connect(
        multiworld.get_region("Traverse Town Plaza [Sora]", player))
    multiworld.get_entrance("Traverse Town 2 [Sora]", player).connect(
        multiworld.get_region("Traverse Town 2 [Sora]", player))
    multiworld.get_entrance("World Map [Sora]", player).connect(
        multiworld.get_region("World Map [Sora]", player))
    multiworld.get_entrance("La Cite des Cloches [Sora]", player).connect(
        multiworld.get_region("La Cite des Cloches [Sora]", player))
    multiworld.get_entrance("The Grid [Sora]", player).connect(
        multiworld.get_region("The Grid [Sora]", player))
    multiworld.get_entrance("The Grid Throughput [Sora]", player).connect(
        multiworld.get_region("The Grid Throughput [Sora]", player))
    multiworld.get_entrance("Prankster's Paradise [Sora]", player).connect(
        multiworld.get_region("Prankster's Paradise [Sora]", player))
    multiworld.get_entrance("Country of the Musketeers [Sora]", player).connect(
        multiworld.get_region("Country of the Musketeers [Sora]", player))
    multiworld.get_entrance("Symphony of Sorcery [Sora]", player).connect(
        multiworld.get_region("Symphony of Sorcery [Sora]", player))
    multiworld.get_entrance("The World That Never Was [Sora]", player).connect(
        multiworld.get_region("The World That Never Was [Sora]", player))

    multiworld.get_entrance("Traverse Town [Riku]", player).connect(
        multiworld.get_region("Traverse Town [Riku]", player))
    multiworld.get_entrance("Traverse Town 2 [Riku]", player).connect(
        multiworld.get_region("Traverse Town 2 [Riku]", player))
    multiworld.get_entrance("World Map [Riku]", player).connect(
        multiworld.get_region("World Map [Riku]", player))
    multiworld.get_entrance("La Cite des Cloches [Riku]", player).connect(
        multiworld.get_region("La Cite des Cloches [Riku]", player))
    multiworld.get_entrance("The Grid [Riku]", player).connect(
        multiworld.get_region("The Grid [Riku]", player))
    multiworld.get_entrance("The Grid City [Riku]", player).connect(
        multiworld.get_region("The Grid City [Riku]", player))
    multiworld.get_entrance("The Grid Solar Sailer [Riku]", player).connect(
        multiworld.get_region("The Grid Solar Sailer [Riku]", player))
    multiworld.get_entrance("Prankster's Paradise [Riku]", player).connect(
        multiworld.get_region("Prankster's Paradise [Riku]", player))
    multiworld.get_entrance("Country of the Musketeers [Riku]", player).connect(
        multiworld.get_region("Country of the Musketeers [Riku]", player))
    multiworld.get_entrance("Country of the Musketeers Green Room [Riku]", player).connect(
        multiworld.get_region("Country of the Musketeers Green Room [Riku]", player))
    multiworld.get_entrance("Symphony of Sorcery [Riku]", player).connect(
        multiworld.get_region("Symphony of Sorcery [Riku]", player))
    multiworld.get_entrance("Symphony of Sorcery Golden Wood [Riku]", player).connect(
        multiworld.get_region("Symphony of Sorcery Golden Wood [Riku]", player))
    multiworld.get_entrance("Symphony of Sorcery Snowgleam Wood [Riku]", player).connect(
        multiworld.get_region("Symphony of Sorcery Snowgleam Wood [Riku]", player))
    multiworld.get_entrance("The World That Never Was [Riku]", player).connect(
        multiworld.get_region("The World That Never Was [Riku]", player))


def create_region(multiworld: MultiWorld, player: int, name: str, data: KHDDDRegionData, options):
    region = Region(name, player, multiworld)
    if data.locations:
        for loc_name in data.locations:
            loc_data = location_data_table.get(loc_name)
            location = KHDDDLocation(player, loc_name, loc_data.code if loc_data else None, region)
            region.locations.append(location)


    if data.region_exits:
        for exit in data.region_exits:
            entrance = Entrance(player, exit, region)
            if not exit in region.exits:
                region.exits.append(entrance)

    return region

def is_location_superboss(locName):
    is_superboss = False

    if locName.find("Secret Portal") > -1 or locName.find("Ultima Weapon") > -1 or locName.find("Unbound") > -1:
        is_superboss = True

    return is_superboss
