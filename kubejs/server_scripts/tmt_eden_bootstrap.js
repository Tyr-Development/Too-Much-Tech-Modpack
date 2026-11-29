// TMT #28: ore-independent Eden bootstrap. Provisional balance, global recipes.
// Create 6.0.10 / KubeJS 7.2. Keep output lists within Create's 4/7 milling/crushing limits.
ServerEvents.recipes(event => {
  event.shapeless('create:andesite_alloy', [
    'minecraft:kelp', 'minecraft:clay_ball', 'minecraft:andesite'
  ]).id('tmt:eden/andesite_alloy');
  event.shapeless('minecraft:tuff', [
    'minecraft:cobblestone', 'minecraft:cobblestone',
    'minecraft:cobblestone', 'minecraft:cobblestone', 'minecraft:charcoal'
  ]).id('tmt:eden/tuff');
  event.shapeless('minecraft:redstone', [
    'minecraft:iron_nugget', 'minecraft:red_dye', 'minecraft:charcoal'
  ]).id('tmt:eden/redstone');

  const drop = (id, chance) => ({ id: id, chance: chance });
  const optional = (ids, chance) => {
    for (const id of ids) {
      if (Item.exists(id)) return [drop(id, chance)];
    }
    return [];
  };
  const process = (type, input, results, ticks, name) => {
    const limit = type === 'milling' ? 4 : 7;
    if (results.length > limit) throw new Error('TMT Eden output limit: ' + name);
    event.custom({
      type: 'create:' + type,
      ingredients: [{ item: input }],
      processing_time: ticks,
      results: results
    }).id('tmt:eden/' + name);
  };

  const basic = [
    'minecraft:iron_nugget', 'create:copper_nugget',
    'create:zinc_nugget', 'minecraft:gold_nugget'
  ];
  const tin = optional(['mekanism:ingot_tin'], 0.02);
  const lead = optional(['mekanism:ingot_lead', 'embers:lead_ingot'], 0.02);
  const nickel = optional(['oritech:nickel_ingot'], 0.02);
  const osmium = optional(['mekanism:ingot_osmium'], 0.02);
  const silver = optional(['embers:silver_ingot'], 0.02);
  const aluminum = optional(['immersiveengineering:ingot_aluminum', 'embers:aluminum_ingot'], 0.02);
  const platinum = optional(['oritech:platinum_ingot'], 0.01);
  const electrum = optional(['createaddition:electrum_nugget'], 0.10);

  // Remove the stock tuff and Create Crafts & Additions recycling variants
  // before adding distinct exact-input processing grades. Check other addons at integration.
  event.remove({ id: 'create:crushing/tuff' });
  event.remove({ id: 'createaddition:crushing/tuff_recycling' });
  process('milling', 'minecraft:tuff', basic.map(id => drop(id, 0.05)), 350, 'mill_tuff');
  process('crushing', 'minecraft:tuff', [
    drop('minecraft:flint', 0.25), ...basic.map(id => drop(id, 0.10)),
    ...electrum, ...tin
  ], 350, 'crush_tuff');

  // Vanilla polished tuff is available by hand from tuff, before a stonecutter.
  // Separate grade avoids overflowing either Create recipe serializer.
  process('milling', 'minecraft:polished_tuff', [
    drop('minecraft:quartz', 0.05),
    ...tin.map(x => drop(x.id, 0.01)),
    ...lead.map(x => drop(x.id, 0.01)),
    ...nickel.map(x => drop(x.id, 0.01))
  ], 350, 'mill_polished_tuff');
  process('crushing', 'minecraft:polished_tuff', [
    drop('minecraft:quartz', 0.10), ...lead, ...nickel, ...osmium,
    ...silver, ...aluminum, ...platinum
  ], 350, 'crush_polished_tuff');
});
