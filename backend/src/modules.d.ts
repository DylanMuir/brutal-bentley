declare module "*.html" {
  const content: string;
  export default content;
}
declare module "exifr/dist/lite.esm.mjs" {
  import exifr from "exifr";
  export default exifr;
}
