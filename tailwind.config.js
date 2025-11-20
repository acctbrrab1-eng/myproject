
/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./templates/**/*.html",
    "./**/templates/**/*.html",
    "./static/**/*.js",  // optional (if you use JS files with Tailwind classes)
  ],
  theme: {
    extend: {},
  },
  plugins: [],
};
