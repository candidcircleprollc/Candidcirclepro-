/*
  EDIT THIS FILE to run your store. No other file needs to change for normal updates.

  - status: "available" | "soon" | "preorder"
  - price: number in USD, or null for "Price to be announced"
  - links: where the Buy button goes. Use your checkout pages:
      { label: "Amazon", url: "https://..." }, { label: "Stripe", url: "https://buy.stripe.com/..." }
  - cover: path to an image in /covers (example "covers/diamond-exchange.jpg").
      Leave null and the store draws a title cover for you.
  - audience: "adult" | "kids" | "all"   (kids uses the ages field)
  - sample: true shows a "Sample listing" tag. Delete the flag once the entry is real.
*/
window.STORE = {
  brand: "Candid Circle Pro",
  author: "Michael Patterson Sr.",
  location: "Orlando, Florida",
  contactEmail: "michaelscreationz1@gmail.com",
  baseCurrency: "USD",
  // Fallback exchange rates (1 USD = x). Live rates replace these when the device is online.
  rates: { USD: 1, EUR: 0.92, GBP: 0.79, CAD: 1.37, AUD: 1.52, BRL: 5.2, MXN: 18, INR: 84, NGN: 1500, ZAR: 18, JPY: 150 },
  items: [
    {
      id: "the-diamond-exchange",
      type: "book",
      title: "The Diamond Exchange",
      subtitle: "A Michael Patterson Sr. Novel",
      genre: "Crime thriller",
      audience: "adult",
      status: "soon",
      price: null,
      formats: [],
      blurb: "An Orlando crime thriller built on adventure, humor and sharp dialogue. It opens with a chapter called The Furniture Job.",
      links: [],
      cover: null
    },
    {
      id: "the-poetic-violator",
      type: "book",
      title: "The Poetic Violator",
      subtitle: "A three-book horror series",
      genre: "Horror",
      audience: "adult",
      advisory: true,
      status: "soon",
      price: null,
      formats: [],
      blurb: "Adult horror in a three-book series. Contains violence. Parental advisory.",
      links: [],
      cover: null
    },
    {
      id: "five-stories-zero-boring-days",
      type: "book",
      title: "Five Stories, Zero Boring Days!",
      subtitle: "Story Three: The Treasure Hunt That Went Terribly Right",
      genre: "Children's stories",
      audience: "kids",
      ages: "10-13",
      status: "soon",
      price: null,
      formats: [],
      blurb: "A story series for ages 10 to 13: five stories, and not one boring day in any of them.",
      links: [],
      cover: null
    },
    {
      id: "enlightened-dragon-core",
      type: "book",
      title: "Enlightened Dragon Core",
      subtitle: "Graphic novel trilogy",
      genre: "Graphic novel",
      audience: "kids",
      ages: "10-13",
      status: "soon",
      price: null,
      formats: [],
      blurb: "Red Dragon leads the Enlightened Dragon Core on the planet Plunar. A trilogy for ages 10 to 13 with real stakes.",
      links: [],
      cover: null
    },
    {
      id: "art-sample-print-1",
      type: "art",
      title: "Sample Print One",
      subtitle: "Replace with your artwork",
      genre: "Fine art print",
      audience: "all",
      status: "available",
      price: 25,
      formats: ["12 x 18 in print"],
      blurb: "Swap this entry for a real piece: add a title, a photo in /covers, a price and a checkout link.",
      links: [],
      cover: null,
      sample: true
    },
    {
      id: "art-sample-print-2",
      type: "art",
      title: "Sample Print Two",
      subtitle: "Replace with your artwork",
      genre: "Fine art print",
      audience: "all",
      status: "available",
      price: 40,
      formats: ["18 x 24 in print"],
      blurb: "Swap this entry for a real piece: add a title, a photo in /covers, a price and a checkout link.",
      links: [],
      cover: null,
      sample: true
    }
  ]
};
