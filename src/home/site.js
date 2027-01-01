// Everything the website says, and how it looks. index.html and tour.html are filled from this file when the site is built (src/home/page.js).
// Only facts from the listing, the photos or the owner. Leave a part out (or empty) and it disappears from the page.
export default {
  name: 'Luna', // the cabana; the place around it is Seraya Retreat
  full: 'Luna – Seraya Retreat',
  place: 'Seraya Retreat, Unawatuna, Sri Lanka',
  title: 'Luna – Seraya Retreat: a two-storey cabana in Unawatuna',
  description: 'A two-storey timber-roofed cabana for four in Unawatuna, Sri Lanka, beside the pool of Seraya Retreat. Walk through it in 3D and see the floor plan.',

  // Accent: the dark pool tiles. Greys lean slightly towards the same green.
  theme: { page: '#f5f6f5', raised: '#e6eae8', card: '#fdfefd', ink: '#17211f', soft: '#46524f', muted: '#5f6b68', accent: '#0d5057', accentDark: '#083b41', night: '#12201f', font: '"Schibsted Grotesk Variable",system-ui,sans-serif', corner: '3px' },

  hero: { photo: 'hero', alt: 'The cabana with its steep tiled roof, seen across the pool', focus: '50% 42%', focusPhone: '46% 50%', head: 'A tall timber roof, two bedrooms, a pool alongside', text: 'Luna is a two-storey cabana for four at Seraya Retreat in Unawatuna. The cabana is yours alone. The pool and the restaurant are shared with the other guests.' },
  // The drawing of the house cut in half. Its sizes come from villa/measured.json.
  section: {
    head: 'One house, two floors under the same roof',
    text: 'The stairs climb from the ground-floor bedroom to a loft that looks back down into it. Two people sleep below and two above, and everybody uses the same bathroom.',
    parts: [
      { at: 'loft', name: 'Loft bedroom', text: 'Double bed under the slope, glass front, balcony' },
      { at: 'bed1', name: 'Ground-floor bedroom', text: 'King bed, desk, TV, air conditioning' },
      { at: 'bath', name: 'Bathroom', text: 'Rain shower under a roof light' },
    ],
  },
  facts: [['Guests', 'Up to 4'], ['Beds', '1 king, 1 double'], ['Bathrooms', '1'], ['Pool', 'Shared'], ['Restaurant', 'Shared, on site'], ['Wifi and desk', 'Yes']],
  // at: the stop in the 3D tour. room: the room whose size is shown. width: 4 to 8 of 12 columns, two in a row add up to 12.
  rooms: [
    { at: 'bedside', room: 'bed1', photo: '07', alt: 'The ground-floor bedroom with a king bed, long linen curtains and the loft above', name: 'Ground-floor bedroom', text: 'The king bed floats on a timber base with light underneath. Half the room is open to the ridge, the other half sits under the loft.', width: 7 },
    { at: 'bed1', photo: '05', alt: 'Black steel stairs leading up to the loft under the timber ceiling', name: 'Up the stairs', text: 'Seven closed steps, a landing, then open wooden treads to the loft.', width: 5 },
    { at: 'bath', room: 'bath', photo: '17', alt: 'The bathroom with patterned tiles, log beams and a stone wall', name: 'Bathroom', text: 'Daylight falls between old logs onto patterned tiles. The wall behind the toilet is rough stone, the one beside it pebbles.', width: 5 },
    { at: 'loft', room: 'loft', photo: '04', alt: 'The loft bed beside the glass front and the balcony', name: 'Loft bedroom', text: 'A double bed with its head under the slope. The glass front opens to a balcony with woven cane panels.', width: 7 },
  ],
  roomsText: 'Reddish timber overhead, cane, linen and dark steel. Pick a photo to stand in that room in 3D.',
  outside: {
    head: 'Out of the door: veranda, lawn, pool',
    text: 'The veranda has two cane armchairs and faces the lawn. The pool runs along the west side of the house, with a timber deck on its far edge.',
    photos: [{ photo: '18', alt: 'The veranda with two cane armchairs, the balcony above it', caption: 'Veranda and balcony', width: 5 }, { photo: '15', alt: 'The pool in the evening with the arched stone bench at its end', caption: 'The shared pool in the evening', width: 7 }, { photo: '16', alt: 'Loungers on the deck beside the pool, seen from above', caption: 'Deck and loungers', width: 7 }, { photo: '19', alt: 'Kettle, blue cups and water lilies on the wooden counter', caption: 'Kettle and cups in the bedroom', width: 5 }],
  },
  restaurant: { photo: '01', alt: 'The restaurant with timber posts, cane chairs and two leaf paintings', head: 'Meals a few steps from the door', text: 'The restaurant of Seraya Retreat is across the pool, open on two sides, with timber tables and trees growing beside it.', at: 'dining' },
  tour: { photo: 'tour', alt: 'The ground-floor bedroom, as it looks in the 3D tour' }, // a picture made with npm run shot
  near: [], // only what the listing or a checked source says
  season: null,
  photo: { photo: '06', alt: 'The king bed under a lit arch, with the pool outside the windows' }, // beside the booking form
  maxGuests: 4,
  contact: { whatsapp: '', email: '', airbnb: 'https://www.airbnb.com/rooms/1813164321346828169' },
};
