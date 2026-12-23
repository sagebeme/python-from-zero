# The kanga: how the website looks, and why

**The idea:** a kanga is the printed cloth worn all over East Africa. It has a border, a field with a repeated shape, and a saying in capital letters. This site is one kanga. Its field has a hundred cashew shapes (*korosho*, a classic kanga motif), one for each day, and a shape fills with yellow when you finish its day. The saying is a real Swahili proverb: *Haba na haba hujaza kibaba*, little by little fills the measure. It's true of a savings group, and of a hundred days.

## Rules

- **One cloth.** The red field with its black band is the top of each page. Everything below is quiet.
- **The shapes are the progress bar, and also links.** Filled means done, a thick yellow outline means next. Screen readers hear the day's title and "done", so colour never carries it alone.
- **Yellow marks one thing**: what you've done, and the one button.
- **Black is for the screen**: whatever a program prints is light text on black, on every page. Code you write is on grey.
- **Type:** Barlow Condensed for headings and the saying, Barlow for reading, Fira Mono for code.
- **No cards, shadows, gradients or icons.** Square corners.
- **No invented numbers.** The days and files come from `assets/course.js`, made from the lessons. The home page's small programs are in `assets/samples.js`.

## Colours

| Name | Light | Dark | For |
|---|---|---|---|
| cloth | `#A3122B` | `#7E0E22` | the field |
| band | `#1B1114` | `#1B1114` | the border, and what programs print |
| yolk | `#FFD23F` | `#FFD23F` | done, and the button |
| ground | `#F6F5F7` | `#161113` | the page |
| ink | `#1B1114` | `#EEE6EA` | text |
| link | `#A3122B` | `#FF9AA8` | links, focus |

## Widths

Twenty shapes in a row, and ten below 700 px. From 900 px a lesson has a margin with your files and commands. Nothing moves by itself.
