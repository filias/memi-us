"""What each category is, for its landing page, side panel and search snippet.

Read by MemiConfig(category_descriptions=...). Each says what the card shows
and what to answer, with a few of the names people search for; {count} is the
category's size, kept current by the engine. Under ~160 characters, so the
search snippet shows it whole.
"""

DESCRIPTIONS = {
    # -- Culture --
    "culture:monuments": "Name {count} American landmarks from a photo, from the Statue of Liberty and the Golden Gate Bridge to Mount Rushmore and the Alamo.",
    "culture:people": "Who is it? Recognise {count} famous Americans: presidents, inventors, singers, actors and athletes, from Abraham Lincoln to Taylor Swift.",
    # -- Geography --
    "geography:states:capitals": "The capitals of all {count} US states: the map shows the state, you name its capital, from Sacramento to Albany. Play them all or one region.",
    "geography:states:flags": "The flags of all {count} US states. Name each one, or pick a region: the Northeast, Southeast, Midwest, Southwest or West.",
    "geography:states:shapes": "Name all {count} US states from a map that highlights each one, from Alabama to Wyoming. Play the whole country or one region.",
    # -- Nature --
    "nature:animals": "Name {count} American animals from photos, from the bald eagle and the American bison to the grizzly bear, the alligator and the manatee.",
    "nature:landscapes": "Name {count} natural wonders of the United States, from the Grand Canyon and Yellowstone to Niagara Falls, Death Valley and Denali.",
    "nature:plants": "Name {count} American trees, cacti and wildflowers, from the giant sequoia and the Joshua tree to the saguaro and the California poppy.",
    # -- Sports --
    "sports:nba teams": "Name all {count} NBA teams from their logos, from the Boston Celtics and Chicago Bulls to the Los Angeles Lakers. Play one conference or both.",
    "sports:nfl teams": "Name all {count} NFL teams from their logos, from the Green Bay Packers and Dallas Cowboys to the Kansas City Chiefs. Play the AFC, the NFC or both.",
}
