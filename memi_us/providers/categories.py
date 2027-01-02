"""US category providers."""

from typing import ClassVar

from memi_engine import CategoryProvider, ScientificNameProvider, register
from memi_engine import images

from memi_us.categories.states import (
    ALL as STATE_LIST,
    ABBREVIATIONS as STATE_ABBREVS,
    CAPITALS as STATE_CAPITALS,
    CAPITAL_WIKIPEDIA as CAPITAL_WIKI,
    REGIONS as STATE_REGIONS,
)
from memi_us.categories.nba import (
    ALL as NBA_LIST,
    WIKIPEDIA as NBA_WIKI,
    CONFERENCES as NBA_CONF,
    LOGOS as NBA_LOGOS,
)
from memi_us.categories.nfl import (
    ALL as NFL_LIST,
    WIKIPEDIA as NFL_WIKI,
    CONFERENCES as NFL_CONF,
)
from memi_us.categories.monuments import (
    ALL as MONUMENT_LIST,
    WIKIPEDIA as MONUMENT_WIKI,
    LOCATIONS as MONUMENT_LOCATIONS,
)
from memi_us.categories.people import ALL as PEOPLE_LIST
from memi_us.categories.landscapes import (
    ALL as LANDSCAPE_LIST,
    WIKIPEDIA as LANDSCAPE_WIKI,
    LOCATIONS as LANDSCAPE_LOCATIONS,
)
from memi_us.categories.animals import (
    ALL as ANIMAL_LIST,
    WIKIPEDIA as ANIMAL_WIKI,
    SCIENTIFIC_NAMES as ANIMAL_SCIENTIFIC,
)
from memi_us.categories.plants import (
    ALL as PLANT_LIST,
    WIKIPEDIA as PLANT_WIKI,
    SCIENTIFIC_NAMES as PLANT_SCIENTIFIC,
)


# The United States, Alaska and Hawaii included. Wikidata coordinates outside
# it belong to something other than the place on the card, so they get no map.
US_BOUNDS = ((18.0, 72.0), (-180.0, -65.0))


def _state_map(state):
    """Locator map for a US state from Wikimedia Commons."""
    abbr = STATE_ABBREVS.get(state)
    if not abbr:
        return None
    return images.get_commons_file_image(f"Map of USA {abbr}.svg")


class StateFlagsProvider(CategoryProvider):
    key = "geography:states:flags"
    image_outline = True  # a flag's white keeps apart from a white card
    items = STATE_LIST
    filters = {"region": STATE_REGIONS}

    def get_image(self, item):
        clean_name = item.split("(")[0].strip()
        result = images.get_wikipedia_image("Flag of " + clean_name)
        if result and result.get("image"):
            result["name"] = clean_name
            return result
        return None


class StateCapitalsProvider(CategoryProvider):
    key = "geography:states:capitals"
    items = STATE_LIST
    filters = {"region": STATE_REGIONS}

    def get_image(self, item):
        result = _state_map(item)
        if result:
            clean_name = item.split("(")[0].strip()
            capital = STATE_CAPITALS.get(item, "Unknown")
            result["clue"] = clean_name
            result["name"] = capital
            return result
        return None

    def get_clue(self, item):
        return item.split("(")[0].strip()

    def get_wikipedia_title(self, item):
        # The answer is the capital; the card is a Commons map.
        title = CAPITAL_WIKI.get(item)
        return ("en", title) if title else None


class StateShapesProvider(CategoryProvider):
    key = "geography:states:shapes"
    items = STATE_LIST
    filters = {"region": STATE_REGIONS}

    def get_image(self, item):
        result = _state_map(item)
        if result:
            result["name"] = item.split("(")[0].strip()
            return result
        return None

    def get_wikipedia_title(self, item):
        # Items are the states' article titles; the card is a Commons map.
        return ("en", item)


_NBA_CONF_FILTER = {
    "eastern": [name for name, c in NBA_CONF.items() if c == "Eastern"],
    "western": [name for name, c in NBA_CONF.items() if c == "Western"],
}


class NBATeamsProvider(CategoryProvider):
    key = "sports:nba teams"
    items = NBA_LIST
    light_bg = True
    override_name = True
    filters = {"conference": _NBA_CONF_FILTER}

    def get_image(self, item):
        logo = NBA_LOGOS.get(item)
        if logo:
            return {"name": item, "image": logo}
        return images.get_wikipedia_image(NBA_WIKI.get(item, item))

    def get_wikipedia_title(self, item):
        # Most cards are local logos without an article link.
        return ("en", NBA_WIKI.get(item, item))

    def get_tag(self, item):
        return f"{NBA_CONF.get(item, '')} Conference"


_NFL_CONF_FILTER = {
    "afc": [name for name, c in NFL_CONF.items() if c == "AFC"],
    "nfc": [name for name, c in NFL_CONF.items() if c == "NFC"],
}


class NFLTeamsProvider(CategoryProvider):
    key = "sports:nfl teams"
    items = NFL_LIST
    override_name = True
    filters = {"conference": _NFL_CONF_FILTER}

    def get_image(self, item):
        return images.get_wikipedia_image(NFL_WIKI.get(item, item))

    def get_tag(self, item):
        return f"{NFL_CONF.get(item, '')} Conference"


class MonumentsProvider(CategoryProvider):
    key = "culture:monuments"
    map_zoom = 15
    map_bounds = US_BOUNDS
    items = MONUMENT_LIST
    override_name = True
    tag_style = "plain"

    def get_image(self, item):
        return images.get_wikipedia_image(MONUMENT_WIKI.get(item, item))

    def get_tag(self, item):
        return MONUMENT_LOCATIONS.get(item)


class PeopleProvider(CategoryProvider):
    key = "culture:people"
    items = PEOPLE_LIST
    question = "who is it?"

    # As they're best known, not as they look today: a Commons photograph
    # from their years of fame instead of Wikipedia's recent one.
    PHOTOS: ClassVar[dict[str, str]] = {
        "Bob Dylan": "Bob Dylan 1963.jpg",
        "Madonna": "Madonna Press Photo (1987).jpg",
    }

    def get_image(self, item):
        found = images.get_wikipedia_image(item)
        photo = self.PHOTOS.get(item)
        picture = photo and images.get_commons_file_image(photo)
        if picture:
            return {**(found or {"name": item}), "image": picture["image"]}
        return found

    def get_tag(self, item):
        desc = images.get_wikipedia_description(item)
        if desc:
            desc = desc.replace("(born ", "(").replace("(", "").replace(")", "")
            return desc
        return None


class LandscapesProvider(CategoryProvider):
    key = "nature:landscapes"
    map_zoom = 9
    map_bounds = US_BOUNDS
    items = LANDSCAPE_LIST
    override_name = True
    tag_style = "plain"

    def get_image(self, item):
        return images.get_wikipedia_image(LANDSCAPE_WIKI.get(item, item))

    def get_tag(self, item):
        return LANDSCAPE_LOCATIONS.get(item)


class AnimalsProvider(ScientificNameProvider):
    key = "nature:animals"
    items = ANIMAL_LIST
    override_name = True
    scientific_names = ANIMAL_SCIENTIFIC

    def get_image(self, item):
        return images.get_wikipedia_image(ANIMAL_WIKI.get(item, item))


class PlantsProvider(ScientificNameProvider):
    key = "nature:plants"
    items = PLANT_LIST
    override_name = True
    scientific_names = PLANT_SCIENTIFIC

    def get_image(self, item):
        return images.get_wikipedia_image(PLANT_WIKI.get(item, item))


register(StateFlagsProvider())
register(StateCapitalsProvider())
register(StateShapesProvider())
register(NBATeamsProvider())
register(NFLTeamsProvider())
register(MonumentsProvider())
register(PeopleProvider())
register(LandscapesProvider())
register(AnimalsProvider())
register(PlantsProvider())
