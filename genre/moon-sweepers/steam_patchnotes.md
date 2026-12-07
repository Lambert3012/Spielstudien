# Ankündigungen/Patchnotes Moon Sweepers (8)

## 2026-10-24 – Moon Sweepers 1.0.3 Patch

Saves

Heavily cleaned bases load again. Some big worlds looked corrupted and wouldn't load properly; the save files were fine, and they now load normally.
Saves now protect themselves: a damaged save is repaired automatically as it loads, from its backup or a recent snapshot, and every save is checked before it replaces the previous one. You'll get a message if anything had to be repaired.


Multiplayer

Upgrades are shared: the whole crew uses the host's upgrade matrix, and anyone's purchase upgrades everyone. Older saves keep the highest level anyone had bought.
Host controls: in the ESC menu, Your Crew lists everyone. The host can kick or ban a player; banned players can't join that save again, and the host can unban them there.
Splitters and mergers built by crewmates now work.


Performance

The game runs faster, especially on big bases: up to about 20% higher frame rates in our tests.
Smoother driving across the Moon, faster teleports between stations and fewer stutters while the ground loads in.
Ground hidden behind the Moon's horizon is no longer drawn.


Building

Splitters and mergers snap straight onto each other, port to port.
While carrying a capsule, you can put it onto a belt right where you aim.
Machines can stand across several foundations, so pressure chambers, stone presses and garages fit on square foundations.
The deposit intake now pays exactly what its screen shows. Dust and stone arriving by belt are paid as they come in.


Vehicles

Your vehicles work at every garage: any garage can call them back, store them and upgrade them, and you won't be offered a vehicle you already own.
Demolishing a garage no longer deletes the vehicles kept there. They move to another garage, or wait for the next garage you build.
No more "Exited ..." message when you leave a vehicle, or message when a crewmate takes yours.


Look

New menu icons for the upgrade tree, garage, radio, robot dock and whiteboard.
New compass icons, each in its own colour: dust stations, crewmates, waypoints and the sector readout.


Important: All crewmates must be on version 1.0.3 to play together.

## 2026-10-24 – A Message From the Developers

Thank you & we are sorry!First of all we want to thank you all for being a part of this community!We're incredibly happy to see so many people playing and enjoying Moon Sweepers. Seeing your feedback, reviews and the fun you're having with friends means the world to us. We also want to acknowledge that the launch hasn't been perfect. We've seen your reports about crashes, performance issues, multiplayer bugs, lack of automation and progression balancing. We completely understand how frustrating these issues can be and we're truly sorry to everyone whose experience has been affected. We're a small development team of just two people and we've been working incredibly hard to fix these problems as quickly as possible. We're reading your feedback, investigating reported issues and releasing updates to make the game better every day.What We've Been Working OnWe've already released an update addressing several major issues, including:Multiplayer upgrades: Upgrades are now shared across the entire crew.Performance: Significant optimizations to improve FPS and reduce resource usage for Windows.Save files: Fixes for worlds that previously failed to load, along with improved save protection.Multiplayer: Added host controls to kick and ban disruptive players. Automation: Fixes and improvements to conveyor belts, mergers, splitters, and production systems.What's Next?We're continuing to focus on the issues you've reported, especially:J.O.O.N.A.S units stopping when players move away. Remaining crashes and performance problems.Automation reliability and production issues.Progression balancing and quality-of-life improvements.We're aiming to release another update within the next few days, with the J.O.O.N.A.S issues and performance issues being one of our highest priorities.Thank You for Your Patience We know there's still plenty of work ahead and we're committed to making Moon Sweepers the game we all want it to be. As a two-person team, we might not be able to fix everything overnight, but we're listening, we're working and we're not slowing down. Join our Discord community to easily report bugs, share your ideas/suggestions and stay up to date with the latest news, updates and development progress of Moon Sweepers. Your feedback helps us make the game better!Thank you for giving Moon Sweepers a chance and supporting our little game. It genuinely means more to us than you might imagine. ❤️

## 2026-10-25 – Moon Sweepers 1.0.4 Patch

Moon Sweepers 1.0.4 Patch is now out!

Update 1.0.4 brings major J.O.O.N.A.S. improvements, new suit gear, a better Moon map, much faster saving on big bases, automatic save backups and a long list of multiplayer and bug fixes.

NEW FEATURES

Night Vision Goggles: New $350 suit upgrade. Press N to cycle between helmet lamp → goggles → off. Nights look like daytime without shadows. Goggles are also visible on your astronaut.
Improved Moon Map: Right-click to set waypoints, focus or teleport. All robots now appear on the map with their current activity. Toggle each robot type on or off.
Teleport Panel: View and teleport between the stations you've discovered.
Suit HUD Icons: New indicators next to the dust gauge for lamp/goggles, jetpack boosts and gravity boots.
Helmet Lamp Upgrades: Moved to the supply wall.
Capsule Catcher: The glass now shows the collected dust, and capacity is increased to 100 kg.


J.O.O.N.A.S. IMPROVEMENTS

No More Dock Trips: J.O.O.N.A.S. cleans a sector and launches capsules to the nearest catcher from anywhere while moving on to the next sector.
2x Faster Cleaning: Cleans one hex at a time from the outside in until it's 100% done. Less circling and much less idle time.
Smarter Navigation: Finds its way around buildings and skips hexes it can't reach.
Always Working: Keeps cleaning even when no players are nearby.
Improved Bin Indicator: The gauge flashes red when full. Look at J.O.O.N.A.S. to see its information panel.
Sector Tracking: Shows which sector J.O.O.N.A.S. is currently cleaning.


SAVING & BACKUPS

Much Faster Saving: Saving large, heavily cleaned bases now takes a fraction of a second instead of up to half a minute.
Faster Quitting: Quitting the game or returning to the main menu no longer leaves you waiting on "Saving your progress...".
Automatic Backups: Each save slot now keeps up to 5 full backups of your world, taken a minute into every session and then every 30 minutes. They are stored outside Steam Cloud, in:
C:\Users\\AppData\LocalLow\DragDropGames\MoonSweepers\Backups
Automatic Repair: If a save or part of it is ever damaged, the game restores it from your backups when the world loads and lets you know.
Crash Recovery: After a crash, the game checks your save files on the next start and repairs any that were damaged.


MULTIPLAYER

Ground Synchronization Reworked: Everyone now sees the same cleaned ground, including robot trails and manual cleaning. No more dust reappearing.
Shared Belt Building: Any crewmate can place splitters and mergers on belts built by other players.
Improved Mergers: Mergers now alternate between their inputs.


BUG FIXES & PERFORMANCE

Fixed all machines pausing with "Could not pack a capsule" even with power and materials available.
Fixed players falling through the Moon, including after teleporting between stations.
Fixed foundations not being placeable next to ramps.
Fixed machines failing to build when snapped side by side.
Fixed the map not showing full section payments, including the Region Bounty.
Fixed duplicate chess pieces appearing at stations.
Fixed overlapping key hints near vehicles.
Fixed freezing when switching tools while many robots are working.
Fixed capsules falling beneath foundations after removing belts.
Fixed a J.O.O.N.A.S. error when re-planning the middle of a hex.
Steam Deck / Linux: Fixed startup issues with older Proton versions.
Windows / AMD: DirectX 11 is now the default to prevent AMD GPU crashes. To use DirectX 12, add -force-d3d12 to your Steam launch options.


Note: Saves made in 1.0.4 can't be opened in older versions of the game.

Found a bug? Please report it in our Discord so we can fix it quickly. Thanks for playing Moon Sweepers!

## 2026-10-28 – Moon Sweepers 1.0.5 Patch

Moon Sweepers 1.0.5 Patch

Update 1.0.5 brings a much more flexible building system: build anywhere, build on, under and beside foundations, move what you've built, and machines that snap neatly onto foundations. It also fixes a freeze some players hit shortly after loading their world, makes J.O.O.N.A.S. spread its capsules over your catchers, reduces stutters in big bases and fixes a long list of bugs.

BUILDING

Build Anywhere: Every piece can now be built on dusty ground. The dust under it is pressed flat as it's built, so you no longer have to clean the ground first.
Build On, Under and Beside: Aim at a foundation's top, underside or side to build on, under or beside it. Pieces can also be built out past an edge into the air.
Move Mode: Press R with the building tool to pick up a piece together with everything standing on it, then place it again for free. Belts at its ports follow where they can reach. Right-click puts it back, X switches to remove mode, and R or Esc ends move mode. On a controller, press Y from remove mode.
Full Refund: Removing a piece now gives back its whole price instead of 75%.
Copy Rotation and Style: Middle-clicking a piece to pick it now also copies its rotation and style.
Machines Snap to Foundations: The Stone Press and other machines line up with the foundation you aim at. They sit square to it, flush with its edges or centred on it, and otherwise on a 0.5 m grid. The mouse wheel turns them in 90° steps (30° on hexagonal foundations). Press F to place freely as before.


NEW OPTIONS

Public Game Warning: Starting a public game, or switching your crew to public, now asks you first. It explains what other players can do to your Moon and how to kick or ban them (ESC menu, under YOUR CREW).
Chat Voice Slider: Settings > Audio now has a Chat voice slider for the text-to-speech chat.
Vehicle Camera: New option in Settings > Controls, "Vehicle camera follows behind". Turn it off to keep the camera where you turned it, instead of re-centering behind the vehicle.
Garage Silo Status: A garage whose silo isn't sending its dust out now tells you why, for example "Connect a conveyor belt to its outfeed".


J.O.O.N.A.S.

Smarter Capsule Delivery: J.O.O.N.A.S. now fires each capsule at the emptiest capsule catcher in the nearest group (catchers within 100 m of each other), instead of filling one catcher while the one beside it stays empty. When every catcher in a group is over 80% full, capsules go to the next group.
Fixed hexes cleaned far away from players staying at 99.9% without completing or paying.
Fixed J.O.O.N.A.S. leaving a permanent spot where nothing could be built.


BUG FIXES & PERFORMANCE

Fixed the game freezing ("Not Responding") about half a minute after loading some worlds, every time, on both DirectX 11 and DirectX 12.
No More 10,000 Capsule Limit: Capsules lying on the ground are no longer limited to 10,000. A world can now hold up to 90,000 capsules in total.
Fixed capsules not packing in big bases with many capsules on belts. Q, the Auto-Packer and machines pack again.
Fixed the player running forward on their own (a "stuck W key"), and keyboard and mouse being ignored, while a controller, joystick, wheel or pedals rested off-centre.
Fixed sectors showing 0% cleaned with no dust left. They are now checked when the world loads and finished ones complete and pay. The map no longer shows 0% for a sector that hasn't been measured yet.
Fixed a crewmate teleporting to another station launching the player under them off the map.
Fixed a row of Stone Presses or other machines on foundations being refused with "Keep the whole base on a flat foundation top".
Fixed air hockey tables at the South, East and West stations showing an extra "0 - 0" score.
Fewer garbage collection stutters in big bases.
Fixed memory leaks after leaving a world and after removing structures.


Found a bug? Please report it in our Discord so we can fix it quickly. Thanks for playing Moon Sweepers!

## 2026-10-30 – 600,000

THANK YOU FOR 600,000 PLAYERS!Just one week after launching Moon Sweepers we have already reached 600,000 players and an incredible peak of 70,000 concurrent players! When we started working on Moon Sweepers we never imagined that our little game about cleaning the Moon with a toothbrush would reach this many players around the world.Thank you to everyone who supported us. Thank you to everyone who left a review or reported bugs and most importantly thank you for giving us the opportunity to keep building Moon Sweepers.WHAT'S NEXT? UPDATE 1.1 IN DECEMBERWe've been working hard on fixing bugs and improving the game since launch. But we're also preparing something much bigger.Moon Sweepers 1.1 is planned for December 2026!This will be our first major content update and we're planning to bring a lot more depth to the game.Here's a little sneak peek at what we're working on:New production machines: We're expanding the factory system with many new machines and production chains.New materials and products: Turn lunar resources into more valuable materials through increasingly complex production lines.More tools and upgrades: New ways to clean the Moon and improve your equipment.Better automation: More possibilities for building large automated cleaning operations.Better buildings: More building options and improvements to make designing and expanding your lunar bases easier than ever.Expanded progression: More reasons to keep expanding your factory and cleaning the Moon.Performance improvements: Continued optimization for larger bases and more complex factories.We're especially focused on making the late game more rewarding. We know many of you want more things to unlock and bigger factories to build.Update 1.1 will be our biggest update yet and we can't wait to show you what we've been working on!We'll share more details and previews as we get closer to December. Everything mentioned above is still in development and may change before release.WHAT HAPPENS WHEN THE MOON IS CLEAN?Some of you have been wondering what happens once you've finally cleaned the entire Moon. Does the work end? Do you finally get to retire? Can you put down your tools and enjoy a well-deserved vacation?Spoiler alert: More work.We have some exciting plans for what comes after the Moon is clean. We're not ready to reveal everything just yet but let's just say that cleaning the Moon might only be the beginning of your career.WE'RE JUST GETTING STARTEDEven though we've reached half a million players we're nowhere near finished with Moon Sweepers.We're reading your feedback every day and using it to decide what to improve next. There are still bugs to fix and plenty of things we want to make better. We're doing our best to deliver updates as quickly as possible.Thank you again for making this launch something we'll never forget.Now get back to sweeping.ANOTHER MOON ADVENTURE JUST LAUNCHED!Before we go we'd like to give a shoutout to another indie development team whose game has just launched on Steam!Totally Safe Moon Project is OUT NOW!Play solo or in online co-op with up to 3 friends! Build a tower all the way to the Moon and deliver a powerful laser to save humanity before it's too late!If you've enjoyed your time on the Moon in Moon Sweepers then you might want to check out this completely different kind of lunar adventure.Check out Totally Safe Moon Project on Steam!Congratulations to the developers on their launch! We wish them all the best and hope you'll show them some support!

## 2026-11-16 – Moon Sweepers 1.0.6 Patch

Moon Sweepers 1.0.6 Patch is now out!
Update 1.0.6 is the factory update: belts snap to a grid with clean 45°, 90° and 180° turns, run diagonally and climb ramps and stairs, a whole route is one belt, railings are drawn by the metre and follow platform edges, platform pieces fit together and merge, the build mode shows what it is doing, and big bases run much faster. It also adds DLSS and frame generation, lets you change every key and button, gives hosts a crew menu with player permissions, makes Friends-only crews truly friends-only, and fixes a long list of bugs.

Important: everyone in a crew needs 1.0.6 to play together. A world saved in 1.0.6 no longer opens in 1.0.5 (older saves load as before).

Moon Sweepers also now supports MacOS systems!
BELTSBelts on the Grid: Belts now follow the same grid as machines and foundations: straights and exact 1 m turns, so 90° and 180° turns line up every time. Press F to place freely as before.
45° Belts: A belt's start and end now turn in 45° steps with the mouse wheel. Diagonal belts carry on straight, bend back onto the grid, and two diagonal lanes join with a tight U-turn.
Belts over Ramps and Stairs: Belts now follow the ramps, stairs and platforms under them, several in a row, as one straight belt.
One Belt per Route: A route with turns is built as one belt (up to 30 m), so removing it takes one click. Supports stand at the very end of each belt and on the grid's points, in rows across lanes side by side.
Belt Loops: A belt can end on its own other end to close a loop.
Smarter Connections: A connection the grid's shapes can't reach is routed with quarter turns before falling back to a free curve. A turn with no room now shows its belt in red instead of nothing.
Pack Straight onto a Belt: With dust in your tool, aim at a belt: a blue capsule hologram shows where Q will pack a capsule directly onto it.
Removing a Belt Fills Your Tools: Removing a belt (or undoing one) pours its capsules' dust into your cleaning tools first. Only what doesn't fit is lowered to the ground.
Capsules on belts keep their spacing and never stand touching or inside each other, also at joints, mergers and splitters.

BUILDINGPlace Another: Hold Shift when placing a machine to keep it in hand and place another one. J.O.O.N.A.S. stays in hand by itself, so you can place several in a row without opening the build menu.
Clearer Previews: The preview glides to where you aim, the snap grid shows its points, and when something can't be built the reason is shown at the top centre of the screen.
Building Crosshair: The building tool has its own hexagonal crosshair, and the snap grid has an orange marker.
Flexible Railings: The new Railing in the build menu is drawn like a belt and priced by the metre ($0.60 a metre): straights, turns, 45° runs, slopes and free curves, joining other railings at any end.
Railings Along Edges: Start a railing at a platform's edge and aim along it: the railing follows the edge, round corners and along curved pieces, as one railing. Two clicks put a ring round a circle platform. Press F to draw freely.
Railings Bend into Each Other: A railing joined to another railing's end bends smoothly into it. The mouse wheel switches between curved and straight. A railing now needs ground, a platform, a ramp or stairs under it.
Build Onward: Aim at the outer quarter of a platform's top and the next platform goes on over that edge, level with it. A platform is never placed on the one you are standing on.
Shaped Pieces Fit Together: Triangles, halves, quarters and the other shaped platforms now fill a square together. Aim at the piece, or at the ground left beside it, and the next piece turns to fit. Walls and foundations stand on a square made of several pieces.
Shaped Platforms Merge: A shaped platform that doesn't fit beside another one now merges into it: aim at its cut edge or at the ground it leaves, and the piece goes into the same square, level with it. Placed freely (F) or nudged with the arrow keys across another shaped platform, it is set level with it too.
Less in the Way: Walls and floors no longer block each other: a floor can run over the walls around it, and walls can cross and meet anywhere along each other. Railings never block a piece.
Snap or Free: The build prompts now show both ways of placing, SNAP and FREE, with the one in use lit. F switches between them.
Catwalks Snap: Every catwalk part (walkways, stairs, ramps, platforms, supports) now snaps to the small grid on a foundation or on the ground and turns in 45° steps, also when it isn't joined to another catwalk part. Press F to place freely as before.
45° Machines: Machines on a square foundation turn 45° a notch.
Stackable Walls: Aim at the face of a wall or corner post to build another one on top of it. Room walls stack a storey at a time.
Walls on the Small Grid: Walls, doors, windows and posts aimed at a platform's top, in from its edges, snap to a 0.5 m grid and turn in 45° steps.
Nudge with the Arrow Keys: With a piece in hand, the arrow keys move it 0.5 m a press (up to 4 m) and Enter places it. The arrow keys no longer walk while the building tool is out; WASD still does.
Nine old pieces that were no longer in the build menu (equipment kiosk, canister rack, cargo locker, floodlight, solar array, battery bank, landing pad, packager and depot foundations) are removed. Any still standing in a save are taken out and refunded at their price.
Tools, mugs and carried capsules no longer clip through belts and walls.
Gravity boots now jump 1.25 m, enough to get onto or over a belt.
The money counter now shows your income per minute while money is coming in, and money you spend on a line of its own. Money back from removing a piece doesn't count as income.

CONTROLSChange Every Key and Button: Settings > Controls > Change keys and buttons lists all 46 controls (on foot, tools, driving, building, map) for keyboard, mouse and controller. Clashes are shown in red and RESET ALL restores the defaults. Chat, undo and the map's zoom and centre keys can be changed too.
The controller column appears only while a controller is connected and shows your controller's own buttons (Xbox, PlayStation and others).
Controller Driving: New option "Controller: accelerate and brake with": triggers and left stick, triggers only, or left stick only. Steering no longer brakes, cancels cruise control or flips a slow vehicle into reverse.
Fixed choosing a card in the build menu with a controller also making you jump or use the jetpack.
Tab Out While Driving: A vehicle keeps cruising and sweeping while the game is in the background.
The shortcut list on the right follows your key changes and now shows Chat and Drop dust.

GRAPHICS & PERFORMANCENVIDIA DLSS: Settings > Graphics > Upscaling now offers DLSS on graphics cards that support it. With DLSS chosen, the new DLSS mode setting picks DLAA, Quality, Balanced or Performance.
Clearer Graphics Settings: Settings > Graphics is grouped into Resolution and Detail, every value sits in the same place, and small marks show how high each setting stands: the right arrow always raises a setting and the left one lowers it. Changes on this page take effect when you press APPLY, which lights up while there is something to apply; leave with changes not applied and the game asks whether to apply or discard them.
Frame Generation: The new Frame generation setting in Settings > Graphics lets your graphics card add frames in between the ones the game draws, so movement looks smoother. It uses NVIDIA DLSS Frame Generation on RTX 40 and newer cards, and AMD FSR or Intel XeSS frame generation on cards that support those. Best when the game already runs at 60 FPS or more. It doesn't run in exclusive fullscreen: choose Borderless fullscreen to use it. With it on, the FPS counter shows the frames on screen and, in brackets, the frames the game draws.
Mega Factories: Belts where nothing moves now sleep, belts far from every player update their capsules less often, and belts pick up capsules for less. Bases with hundreds of belts run much better.
Building in Big Bases: Holding a belt or machine no longer costs around 30 fps in a big base, and building no longer stutters: what you build is saved 2 seconds after the last piece instead of after every piece.
J.O.O.N.A.S. Is Cheaper to Draw: Simpler brushes, far robots drawn together, and hoses and pads merged. Bases with many robots gain the most.
The stations' lobby lights are precomputed when the Moon loads, which cuts the graphics card's work inside stations.
Sector checks run at most twice a second per sector, so robots at work no longer keep re-checking the same sectors.
Almost-Clean Moons: Fixed heavy lag and freezes on a Moon that is almost fully cleaned with many J.O.O.N.A.S. Waiting robots no longer search the whole Moon for dust every few seconds.
Moon Map with Many Robots: The Moon map no longer slows to a crawl with hundreds of robots on it.
Building no longer hitches on a Moon with many robots.

CREWFriends Only Means Friends Only: A Friends-only crew now admits only the host's Steam friends. Before, anyone a crew member invited could also join.
Crew Menu on Tab: Hold Tab and click (either mouse button, A on a controller) to free the pointer and manage your crew without leaving the game. INVITE FRIENDS, WHO CAN JOIN and the ban list sit under the player list; click a player to open their window with their permissions and KICK and BAN. Click outside the menu to close it.
Player Permissions: The host can switch off building, driving or spending the crew's money for any crewmate, and switch them back on. With spending off, building is off too. The choice is remembered for that save.
Safer Public Crews: A player who joins a Public crew for the first time starts without building and spending until the host switches them on. Friends and invited players start with everything.
Ping for Everyone: The scoreboard shows every player's ping with signal bars, the host included.
Achievements for the Whole Crew: An achievement unlocked while you play together is unlocked for everyone in the crew, also "It Will Eventually Get There" for a capsule going round a loop of belts.
See What Your Crew Builds: Crewmates now carry the building tool in their hand, and you see the hologram of the piece or belt they are about to place.

BUG FIXESFixed Alt+Tab out of exclusive fullscreen ending the game on DirectX 12 ("Couldn't switch to requested monitor resolution").
"Save unavailable": A save that is blocked for a moment (for example by antivirus or cloud sync holding the file) is now retried at once and again after 5 seconds instead of 30. If a save still fails, the reason is written to Settings > Graphics > CRASH REPORTS so it can be sent to us.
Fixed sectors stuck at 97-99%: Dust under a structure and right beside its footprint, where no tool or robot can reach, no longer counts towards finishing a sector.
Fixed J.O.O.N.A.S. getting stuck inside a station. Robots now go around stations, and one saved inside comes out by itself.
Fixed the sound crackling and distorting near a large factory with many machines running together.
Fixed the jetpack's boost marker not updating while holding the building tool or in remove or move mode.
Fixed mugs and capsules that couldn't be picked up when lying beside something else you can interact with.
Fixed a crewmate who rejoined during the first shift getting locked outside the supply room. The doorway barrier now lets players in from outside.
Fixed the ground staying lit at night at spots on the far side of the Moon from a station.
Fixed a darker box over the middle of the main menu as the studio intro faded out.
A solar tracker's servo sound now plays only while it actually turns.
Fixed two crew messages that were shown in English in every language.
Fixed Settings > Graphics > CRASH REPORTS opening the Documents folder instead of the crash reports folder.
The Moon map shows 100% cleaned only when every sector is clean. It rounded up before.
Fixed the Moon map drawing its sectors upside down under the robots and markers on some graphics settings.
The Moon map now picks exactly what is under the pointer when zoomed in.
The key hints no longer pop up every time you get on or off a vehicle.

Found a bug? Please report it in our Discord so we can fix it quickly. Thanks for playing Moon Sweepers!

## 2026-11-23 – This Is My Job Now - Steam Award

Who knew cleaning the Moon could become a full-time job?What started with a toothbrush quickly turned into hours of sweeping lunar dust, upgrading equipment, building factories and cleaning the Moon together with friends.We would love to see Moon Sweepers nominated for the "This Is My Job Now" Steam Award! \[Vote Link]If you've spent countless hours cleaning the Moon and turned lunar dust into your daily routine, we would greatly appreciate your nomination.Thank you for your incredible support and for making Moon Sweepers bigger than we ever imagined. We're just getting started and have plenty of new content planned for the future!Stay tuned for our upcoming roadmap and the 1.1 update coming in December. In the meantime, get back to sweeping the Moon!

## 2026-12-02 – Moon Sweepers 1.0.7 Patch

Moon Sweepers 1.0.7 Patch

Update 1.0.7 is the Steam Deck update: everything in the game now works with just the Deck's own controls (chat, changing controls, chess, the Moon map, the build mode and every menu), and text on small screens is easier to read. It also fixes being stuck under your own base, the game hanging after Alt+Tab from exclusive fullscreen, and saves that failed without saying why, fixes money achievements that didn't unlock for crews, and lets the Moon's owner remove other players' vehicles.

STEAM DECK & CONTROLLERS

Readable on Small Screens: On screens smaller than 1080p (like the Steam Deck's 1280x800), the HUD keeps its size and no text is drawn smaller than a Deck can comfortably show.
Chat with a Controller: The pause menu has a CHAT button while a controller is connected. It opens Steam's on-screen keyboard, and what you type is said and sent to your crew as usual.
Change Controls with a Controller: Settings > Controls opens on the controller's column when you use a controller, and any controller button cancels waiting for a key.
Chess with a Controller: Move around the board with the left stick or D-pad, press A to pick up and place a piece and X for a new game.
Moon Map: The D-pad's left and right now choose the rows of SHOW ON MAP and TELEPORT, and A switches a row or teleports to the station chosen.
Build Mode: The mode bar now shows the controller's real buttons in remove and move mode (Y goes between them). D-pad right places a splitter, merger or packager freely next to belts, as Alt does on the keyboard.
Your Astronaut: The main menu's astronaut editor now works with a controller, and its colour sliders move with left and right.
On the main menu's crew screen, the host can change who can join with LB and RB (Q and E on the keyboard).
Removing a track from the radio's queue no longer moves the controller's choice to the close button.
Hints now show the controller's buttons instead of keyboard keys in the capsule messages, the supply wall's quick slot messages, the radio's mute button and the public game warning. The garage no longer shows Store on another player's vehicle.
The controls list names a Steam Deck's controller.
On a Steam Deck and on Linux, CRASH REPORTS shows where the reports are instead of opening a window, and the Discord link opens in Steam's overlay.
Frame generation is left out on the Steam Deck and on Linux, where it was never tested. On Windows nothing changes; if it gives you trouble, the launch option -moonframegen-off leaves it out there too.


ACHIEVEMENTS

Money Achievements in a Crew: Everything your crew earns on the Moon you are playing now counts toward the money achievements (Earn $1,000 up to Earn $1,000,000) for everyone playing there. Before, each player only counted the money paid in their own name, so crewmates counted almost nothing. On your own Moon, the money it already holds counts too.
Missing Lower Achievements: If you have one achievement from a row but not one below it (for example Earn $1,000,000 but not Lunar Payday), the missing ones unlock the next time you start the game.
If Steam is slow to answer when the game starts, achievements are no longer lost for that session: the game waits for Steam and asks again.


CREW

Remove Other Players' Vehicles: In the garage's FLEET tab, the Moon's owner can now remove any other player's vehicle (with a confirmation). It is removed with its dust and upgrades, and no money is paid back.
Fairer Crew Money: The host now prices everything a crewmate builds, changes or removes, and pays for crewmates' vehicles and teleports. A crewmate can no longer change the team's money directly, and the money never goes below zero.
Teleporting to a station now puts you inside its lobby, facing the door, instead of on the ground outside, where a base built there could trap you.


BUG FIXES

UNSTUCK Lifts You Out: Standing on the ground under your own decks, UNSTUCK now lifts you onto the top of what is built there. It used to say you weren't stuck.
Fixed the game hanging after Alt+Tab in exclusive fullscreen. Exclusive fullscreen is no longer offered on Windows; a setting kept from before becomes borderless fullscreen of the same size.
Saves That Fail: If the game can't save, it now says why, and the reason is always written to the crash reports. A missing support can no longer stop every save.
Walking with the arrow keys now keeps working with the building tool in hand. If you walk with WASD, the arrow keys still nudge the piece.
The build menu and the pause menu no longer show the mouse pointer while you use a controller.
Crashes on Intel 13th and 14th Generation Processors: The crash to the desktop some players had a minute or a few into a game, on Intel 13th and 14th generation processors, was always in the same piece of code that draws the dust edges of finished sections. That code now runs differently, with the same result on screen. If you still crash, please send us your crash report: it now starts with a short summary of the crash, so even a report pasted into a chat shows it.
Crash reports no longer include your Windows account name from the crash handler's own lines.


Found a bug? Please report it in our Discord so we can fix it quickly. Thanks for playing Moon Sweepers!

