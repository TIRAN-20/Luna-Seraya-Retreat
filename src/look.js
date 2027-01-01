// The only file to touch by hand when a room does not match its photos yet. Everything is optional: what is left out is worked
// out from the light bake. Compare with `npm run shot -- --photos all` and change one thing at a time.
export const LOOK = {
  // Per room id. e: brightness (1.2 = a fifth brighter than worked out). wb: tint [r, g, b]. contrast: 0 flat to 1 strong. mid: which brightness stays the same.
  zones: {
    bed1: { e: 0.9, wb: [1.0, 1, 1.02] }, loft: { e: 0.9, wb: [1.0, 1, 1.04] }, bath: { e: 1.2 }, veranda: { e: 1.12 }, dining: { wb: [0.98, 1, 1.04] }, // warm lamps are on in the photos
    // living: { e: 1.1, contrast: 0.95 }, bed1: { e: 0.9, wb: [0.97, 1, 1.05] },
  },
  // True colours measured in the photos, multiplied onto a material in one room.
  tint: {
    bed1: { sheer: [0.66, 0.59, 0.5] }, loft: { sheer: [0.6, 0.53, 0.44] },
    garden: { stucco: [1.75, 1.72, 1.62], frangi: [1.9, 1.9, 1.7] }, poolside: { stucco: [1.75, 1.72, 1.62], frangi: [1.7, 1.7, 1.5] }, bath: { showerblack: [0.3, 0.55, 0.62] }, veranda: { stucco: [1.22, 1.2, 1.1] }, balcony: { cane: [0.8, 0.78, 0.74] }, // walls in the shade still read as white
    // living: { wall: [0.95, 0.95, 0.9] },
  },
  sun: 1, // strength of the sunbeams
  see: {}, // how far the eye adapts to a brighter place it looks into: { 'living>garden': 0.5 }. Raise it if that view is too dark.
  film: {}, // changes to FILM in src/film.js
  air: { haze: 0.003, hazeMost: 0.16 }, // clear air, as in photo 13. Changes to AIR in src/air.js
};
