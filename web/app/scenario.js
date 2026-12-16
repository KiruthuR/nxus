/* nxus scenario.js — the synthetic cotton scenario, embedded so the dashboard
   works from file:// with no fetch and no build step.

   Numbers are copied from the build brief, section 9 (source of truth), and
   must stay identical to nxus/data/scenario.json. All values are synthetic and
   illustrative; there is no field data, pilot or cooperative behind them.

   Works as a browser global (window.nxus.scenario) and under Node
   (require("./scenario.js")).

   Units: money is illustrative USD; water is m3 per hectare; carbon is net
   tCO2e per hectare (negative = sequestration); land is ha per ha; capital is
   USD per hectare.
*/
(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else (root.nxus = root.nxus || {}), (root.nxus.scenario = factory());
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  return {
    id: "cotton_cooperative_v1",
    title: "Cotton cooperative, one season",
    synthetic: true,
    currency: "illustrative USD",
    source: "Build brief section 9 (synthetic, illustrative)",

    /* Per-hectare coefficients. `use` is keyed by constraint id. */
    activities: [
      {
        id: "conventional_cotton",
        label: "Conventional cotton",
        benefit: 900,
        use: { land: 1, water: 7000, carbon: 2.4, capital: 620 },
        upperHa: 700
      },
      {
        id: "regenerative_cotton",
        label: "Regenerative cotton",
        benefit: 780,
        use: { land: 1, water: 5200, carbon: -1.1, capital: 700 },
        upperHa: 800
      },
      {
        id: "solar_lease",
        label: "Solar lease",
        benefit: 540,
        use: { land: 1, water: 120, carbon: 0, capital: 40 },
        upperHa: 250
      },
      {
        id: "restoration",
        label: "Revegetation",
        benefit: 90,
        use: { land: 1, water: 300, carbon: -3.2, capital: 260 },
        upperHa: 200
      }
    ],

    constraints: [
      { id: "land", label: "Land", limit: 1000, unit: "ha" },
      { id: "water", label: "Water", limit: 6500000, unit: "m3" },
      { id: "carbon", label: "Net emissions", limit: 500, unit: "tCO2e" },
      { id: "capital", label: "Working capital", limit: 900000, unit: "USD" }
    ],

    /* Slider configuration. The three limit sliders move constraint limits;
       the regenerative premium adds to the regenerative cotton benefit only. */
    controls: {
      water: {
        constraint: "water",
        label: "Water limit",
        min: 3500000,
        max: 7000000,
        step: 10000,
        value: 6500000,
        unit: "m\u00B3"
      },
      carbon: {
        constraint: "carbon",
        label: "Carbon limit (net emissions)",
        min: 150,
        max: 900,
        step: 1,
        value: 500,
        unit: "tCO2e"
      },
      capital: {
        constraint: "capital",
        label: "Working capital limit",
        min: 400000,
        max: 1200000,
        step: 5000,
        value: 900000,
        unit: "USD"
      },
      regenerativePremium: {
        activity: "regenerative_cotton",
        label: "Regenerative premium",
        min: -200,
        max: 300,
        step: 5,
        value: 0,
        unit: "USD/ha"
      }
    },

    /* From brief section 9: 40 ha switched from conventional to regenerative,
       against a conventional baseline. Additionality 0.8, permanence 0.8,
       leakage 0.1, conversion limit 20%. The gross change is computed from the
       activity coefficients above, not hardcoded. */
    claim: {
      contributionId: "conv_to_regen_40ha",
      label: "40 ha switched from conventional to regenerative cotton",
      stateVariableId: "soil_carbon",
      switchedHa: 40,
      from: "conventional_cotton",
      to: "regenerative_cotton",
      additionality: 0.8,
      permanence: 0.8,
      leakage: 0.1,
      backingConstraint: "carbon",
      conversionLimit: 0.2,
      issuer: "cooperative",
      validator: "soil_lab"
    },

    participants: [
      { id: "cooperative", label: "Cooperative" },
      { id: "buyer", label: "Buyer" },
      { id: "input_supplier", label: "Input supplier" },
      { id: "lender", label: "Lender" }
    ],

    /* Four parties, four bilateral obligations; gross 2,400 USD, netting to
       400 USD of value that actually has to move. Both totals are recomputed
       from this list rather than trusted from the brief. These are the same
       obligations as nxus/data/scenario.json. */
    obligations: [
      {
        id: "ob_1",
        from: "cooperative",
        to: "buyer",
        label: "Advance repayment",
        amount: 800
      },
      {
        id: "ob_2",
        from: "buyer",
        to: "input_supplier",
        label: "Input purchase",
        amount: 750
      },
      {
        id: "ob_3",
        from: "input_supplier",
        to: "lender",
        label: "Credit facility",
        amount: 450
      },
      {
        id: "ob_4",
        from: "lender",
        to: "cooperative",
        label: "Patronage refund",
        amount: 400
      }
    ]
  };
});
