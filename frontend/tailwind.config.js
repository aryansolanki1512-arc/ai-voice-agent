/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        primary: "#4F46E5",   // indigo
        soft: "#EEF2FF",
      },
    },
  },
  plugins: [],
};
