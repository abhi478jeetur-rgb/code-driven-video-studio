import json

OPENING = "Entire video is 100% raw, unedited iPhone back-camera footage, vertical 9:16, 15 seconds, one continuous handheld shot, no cuts. Normal close-up POV: an unseen person crouches low on the bank just 2 metres away, phone near water level. The person, their hands, shadow, reflection and the iPhone itself are NEVER visible. True phone look: iPhone 24mm main lens, deep focus, auto-focus and auto-exposure hunting, phone HDR, digital sharpening, light noise, slight compression, natural colours."

ENDING = "Natural handheld micro-shake, small pans to follow the action, rolling-shutter wobble on fast motion, real-time speed, real mud and water physics, correct bird anatomy in every frame. iPhone mic sound only: water lapping, insects, a heavy splash, wing flaps, the fish slapping, a deep gulp, one shocked breath from the unseen person, no words, no music. Avoid: cinematic look, film grade, bokeh, slow motion, drone, gimbal, visible person, hands or phone, text, watermark, CGI, cartoon, extra limbs, beak morphing, extra birds, second fish."

PROMPT_DATA = [
    {
        "bird": "Shoebill",
        "loc": "Florida Everglades",
        "middle": "A COLOSSAL, HOUSE-SIZED shoebill stork, scaly slate-grey body, bulbous clog-shaped bill with a razor hook, pale yellow eyes, stiff crest, and thick slate legs, beak as long as a pickup truck, lies UPSIDE DOWN on its back on muddy sawgrass bank of Florida Everglades, tangled cypress roots and Spanish moss behind, hot midday sun, playing dead: belly up, legs like telephone poles sticking straight into the sky, wings spread in the black mud, head lying sideways, eyes shut, beak floating on the dark tea-colored water. Dead still, horseflies buzz. A huge armoured alligator gar drifts up, mouth opening and closing, right against the beak tip. One pale yellow eye opens. The colossal shoebill snaps the gar, rolls over in a big muddy splash and stumbles upright on the bank as the phone wobbles back. It sits, struggles with the heavy gar, tosses it into the air, catches it head-first and begins to swallow it, its throat pouch stretching wide."
    },
    {
        "bird": "Marabou Stork",
        "loc": "Louisiana Bayou",
        "middle": "A MONSTROUS, BUS-SIZED marabou stork, scabby pink featherless head, inflatable pink gular sac, slate-grey wings, white belly, and massive yellow dagger beak as long as a canoe, lies UPSIDE DOWN on its back on slimy brown silt bank of Bayou Teche Louisiana, swamp tupelo trunks and duckweed mats behind, humid afternoon haze, playing dead: belly up, scaly legs sticking straight into the sky, wings spread in the mud, head lying sideways, eyes shut, beak floating on the murky green water. Not a twitch, ripples touch its feathers. A huge sixty-pound blue catfish drifts up, mouth opening and closing, right against the beak tip. One milky grey eye opens. The colossal stork snaps the catfish, rolls over in a big muddy splash and stumbles upright on the bank as the phone wobbles back. It sits, struggles with the heavy catfish, tosses it into the air, catches it head-first and begins to swallow it, its pink throat sack swinging heavily."
    },
    {
        "bird": "Great Blue Heron",
        "loc": "Chesapeake Bay, Maryland",
        "middle": "A GIGANTIC, TWO-STOREY-TALL great blue heron, blue-grey plumage, white crown with black plume, chestnut thighs, and yellow dagger beak as long as a rowing boat, lies UPSIDE DOWN on its back on salt-crusted mud bank of Chesapeake Bay Maryland, tall cordgrass and weathered docks behind, early overcast light, playing dead: belly up, slender dark legs sticking straight into the sky, wings spread in the grey mud, head lying sideways, eyes shut, beak floating on the murky brackish water. Dead still, flies buzz. A huge striped bass drifts up, mouth opening and closing, right against the beak tip. One bright golden eye opens. The colossal heron snaps the bass, rolls over in a big salty splash and stumbles upright on the bank as the phone wobbles back. It sits, struggles with the heavy bass, tosses it into the air, catches it head-first and begins to swallow it, its slender neck stretching wide as the fish slides down."
    },
    {
        "bird": "Dalmatian Pelican",
        "loc": "Flathead Lake, Montana",
        "middle": "AN ENORMOUS, TRUCK-SIZED Dalmatian pelican, silvery-white plumage, curly nape crest, grey bill, and massive orange throat pouch as long as a skiff, lies UPSIDE DOWN on its back on pebble bank of Flathead Lake Montana, pine timber and snow-capped peaks behind, crisp morning light, playing dead: belly up, webbed grey legs sticking straight into the sky, wings spread in the stones, head lying sideways, eyes shut, beak floating on the clear blue water. Not a twitch, gentle chop touches its feathers. A huge cutthroat trout drifts up, mouth opening and closing, right against the beak tip. One pale yellow eye opens. The colossal pelican snaps the trout, rolls over in a big rocky splash and stumbles upright on the bank as the phone wobbles back. It sits, struggles with the heavy trout, tosses it into the air, catches it head-first and begins to swallow it, its translucent pouch bulging and stretching wide."
    },
    {
        "bird": "Bald Eagle",
        "loc": "Kenai River, Alaska",
        "middle": "A TITAN-SIZED, TWO-STOREY-TALL bald eagle, pure white head and tail, dark brown plumage, giant yellow curved bill, and massive yellow legs with black talons as large as pickaxes, lies UPSIDE DOWN on its back on coarse gravel bar of Kenai River Alaska, spruce forest and snowfield ridges behind, northern summer evening light, playing dead: belly up, yellow talon legs sticking straight into the sky, wings spread in the wet stones, head lying sideways, eyes shut, beak floating on the milky turquoise water. Dead still, cold spray touches its feathers. A huge crimson sockeye salmon drifts up, mouth opening and closing, right against the beak tip. One fierce yellow eye opens. The colossal eagle snaps the salmon with iron talons, rolls over in a big icy splash and stumbles upright on the bank as the phone wobbles back. It sits, struggles with the heavy salmon, pins it with massive claws and begins to tear into it."
    }
]

results = []
for i, d in enumerate(PROMPT_DATA, 1):
    full = f"{OPENING} {d['middle']} {ENDING}"
    char_len = len(full)
    print(f"Prompt {i} ({d['bird']} | {d['loc']}): {char_len} chars")
    assert 1750 <= char_len <= 1980, f"Prompt {i} length {char_len} out of bounds!"
    results.append({
        "num": i,
        "bird": d['bird'],
        "loc": d['loc'],
        "full_prompt": full
    })

with open(r"d:\Desktop\2D illustration maker\scratch\first_5_prompts.json", "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2)

print("\nSUCCESS: All 5 prompts strictly between 1,750 and 1,980 characters!")
