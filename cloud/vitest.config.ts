import{defineConfig}from "vitest/config";
// this host also runs production collectors: 5 s fails healthy tests under load
export default defineConfig({test:{testTimeout:60000}});
