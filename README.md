# Pokémon X and Y AP Manual
## About
A Manual Randomizer for Pokémon X and Y, for use with the [Archipelago Manual](https://github.com/ManualForArchipelago) Project. This Manual randomizes all ground items, HMs, Badges, and items given by important characters. Options are included to add hidden items, optional NPCs items, mega evolutions, and a few others. Three different Goal options are available as well, including a sync viable one. The latest stable release of the Manual AP World being in your Custom Worlds folder is required for this to work as expected.

This AP World assumes you know how to your game's save file using [PKHeX](https://github.com/kwsch/PKHeX) (detailed tutorial is included below)

Shoutouts to DNP who made the first versions of the XY Manual including a lot of the very complicated logic required for this game. Also to Malandor for hosting a Pokémon only async, that inspired me to make a more complete version of the Manual that DNP started.

## Check Rewards
- HMs
- TMs
- Badges
- Key Items
- Items from the "Items Pocket"
- Medicine Items
- Berries
- Various text only items used for progression
### Included With Options
 - Mega Stones
 - Roller Skates and Roller Skate Tricks
 - Moves to destroy Background Objects

## Logic Requirements
*These are the items you are expected to receive from the server in order to progress past certain points*
 - Bug Badge to go from Santalune City to Route 4
 - "Being Ready For What Lies Beyond Here" to go from Route 22 to Route 21 (More on how this works in PKHeX tutorial below)
 - Poké Flute to get past the Snorlax on Route 7
 - Rhyhorn Liscense to enter Route 9 and complete the Ambrette Town quest to get past the Route 8 roadblock
 - HM03 Surf and Rumble Badge to get any checks that require you to go through water
 - Cliff Badge to go from Geosenge Town to Route 11
 - Rumble Badge, Completing Tower of Mastery, and Surf to go from Shalour to Route 12 East of the water (or just Surf to go the other way)
 - Lumiose City Power to go from South Lumiose to North Lumiose
 - Power Plant Pass to go from Route 13 to North Lumiose
 - Voltage Badge to go between North Lumiose and Route 14
 - Fairy Badge and completing the Poké Ball Factory to go from Laverre City to Route 15 (or just Fairy Badge to go the other way)
 - "Being Cool Enough to be Able to go Route 15" and access to North Lumiose to access West Route 16
 - Mamoswine Liscense to cross Route 17
 - Psychic Badge to go between Anistar City and Route 18
 - HM04 Strength to get checks behind Strength rocks
 - HM04 Strength to access East Route 16
 - HM05 Waterfall to checks up Waterfalls (only a few checks for the sync goal)
 - Roller Skates to get it items accross rails
 - All eight Badges and Surf to access Victory Road

## Check Locations
### Always Available
- Items given by "important" NPCs
- Item balls you find on the ground
- HMs
- Badges
### Available with options
- Hidden items
- Items given by all other NPCs
- Berry trees
- Shop TMs
- Mega Stones and Mega Evolutions
- Learning Skate Tricks
- Destroying Background Objects

## Available Options
### Three Goal Options
- Become Champion - The default goal where you collect eight Badges and receive the game's credits (ideal for long Syncs or Asyncs)
- Defeat Clemont - A shorter goal that excludes all checks after North Lumiose, where you collect five Badges and defeat the Lumiose Gym Leader (ideal for Syncs)
- Defeat Zygarde at Terminus Cave - A goal similar to the Steven goal from Emerald where you complete the standard goal then go back in to fight a tough final boss (ideal for Asyncs)
### Other Options
- Include NPC Items - Adds checks from all random NPCs that give items
- Randomize Hidden Items - Adds checks for the hidden items found throughout the game
- Require Dowsing Machine - Makes it so you need to receive the Dowsing Machine before you are logically required to pick up hidden items
- Berry Trees - Adds checks for berries from berry trees"
- Shop TMs - Adds checks for purchaseable TMs
- Mega Evolutions - Adds checks for Mega Evolutions and Stones or just Stones
- Roller Skates and Skate Tricks - Adds checks for getting the Roller Skates, learning the Skate Tricks, and a few in the Lost Hotel
- Backgroundsanity - Adds checks for destroying the objects that can appear in the background of battles

## PKHeX Tutorial
This will be a quick guide showing just enough about PKHeX to use this AP World properly.

### Step 1: Download PKHeX
1. Go to the link for the PKHex Github link at the top of this readme
2. Click on Releases then download the zip file from assets
3. Extract the zip file to whatever location you want
### Step 2: Create a Save File
1. Start a new game of vanilla or randomized Pokémon X or Y
2. Save your game when you can
3. Locate your save file on your computer, It will be called "main" (If using Azahar/Citra, right-click the game on the game directory list then go to Open -> Save Data Location)
### Step 3: Load Save in PKHeX
1. Open PKHeX and then click File -> Open
2. Select the save file you created earlier
3. Now that you've loaded your File in PKHeX, go to the "SAV" tab and then we can start adding items
### Step 4: Add Items to Your Game
1. Click on "Items" and that will pop-up the inventory Editor. The pockets were mainly concerned with are the "Key Items" and "HMs & TMs" pockets
2. Whenever you get an HM, the Fishing Rod, Bike, Dowsing Machine, or Mega Ring you can save your game and load the file to add them to your game. However, I recommend addling them all at once and then just not using them until they are "sent" to you
3. To add an item click one of the empty slots and choose the item(s) you want
4. Once you add all your items **Be sure to click on the count for every item and set it to the amount of that item you want**, in most cases this will be one
5. Click Save on the inventory Editor window
### Step 5: Adding Badges and Ability to Mega Evolve
1. Badges impact your ability to use HMs and enter Victory Road
2. Using each HM requires your game to have a certain number of Badges despite logically requiring a specific Badge. This means you may have to give yourself more badges than you've actually been sent. Next I'll show the logically required Badge and the number of Badges actually needed to use each HM
3. Cut - Bug Badge/1 Badge  Strength - Cliff Badge/2 Badges  Surf - Rumble Badge/3 Badges  Fly - Plant Badge/4 Badges  Waterfall - Iceberg Badge/8 Badges
4. To add Badges, click the "Trainer Info" button and then go to Badges/Map check mark the Badge(s) you want then click save
5. Unlocking the Ability to Mega Evolve is also in the "Trainer Info" window, but under the Multiplayer tab.
### Step 6: Add Fly Locations
1. Getting past some roadblocks requires you to Fly to the city on the opposite side if you go backwards from the vanilla order even if you have not "recieved" Fly yet
2. These roadblocks are; Route 22 to Snowbelle City, Route 17 from Anistar City, and Route 16 from Lumiose if you have Strength and the Cliff Badge
3. Note: Your game must have any 4 Badges and a Pokemon knowing Fly added to it to actually use the Fly Locations
4. To add Fly Locations, click the Event Flags button then scroll down the list and check the Can Fly to box for the city you need to get to, then click save
### Step 7: Teaching Your Pokémon Moves (Only neccessary if doing Backgroundsanity)
1. Go to the "Party" tab
2. Right-click a Pokémon and click View
3. Go to the "Moves" tab and select the move(s) you want to teach from the Current Moves dropdown lists
4. Right-click then click Set on the Pokémon you edited
### Step 8: Export Your Edited Save
1. Go to File and then Export SAV
2. Chose the save file that you loaded into PKHex and click Save
3. Reset/Open your game and, if you did everthing right, your bag will have whatever items you added
