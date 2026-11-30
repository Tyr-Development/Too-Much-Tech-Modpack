// TMT #28: owner-directed early mechanical crafting. Other resource chains await native recipe audit.
ServerEvents.recipes(event => {
  event.remove({ id: 'create:crafting/kinetics/mechanical_crafter' });
  event.shapeless('3x create:mechanical_crafter', [
    'create:cogwheel', 'minecraft:crafter', 'create:andesite_alloy'
  ]).id('tmt:eden/mechanical_crafter');
});
