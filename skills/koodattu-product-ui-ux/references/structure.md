# Structure

For deciding what a screen or flow puts first, how it is grouped, and how its
main action works. Do this in plain text and grey boxes, before color or type.

## Write the job down

- **Goal** in the user's words, with no UI terms: "record the set I just did".
- **Situation:** one hand between sets, a pan on the stove, a desk all day.
- **Frequency:** daily, weekly, yearly. Mark it as assumed when nobody
  measured it.
- **The first three questions** the user brings to the screen, in order. Give
  them the first three places.
- **End state:** what must be saved or changed, and what must stay as it was.
- **The costliest likely mistake,** and how the user gets back from it.

## Find the floor

The **floor** is the fewest inputs the job needs if the app used everything it
already knows: last value, usual choice, time, unit, place. Every input above
the floor needs a reason. Count typing, scrolling, waiting, deciding, and
wrong turns as well as taps: one obvious extra tap costs less than a crowded
screen.

## Compare before committing

For a structural choice, sketch three options with the same real content, at
the same phone size, in the hardest realistic state:

1. the current design (for a new screen, the category's usual layout),
2. the smallest change that could fix the problem,
3. a different organisation.

If two differ only in color, radius, or spacing, redraw one. Compare them on
what is visible before any tap, the first action, repeated work, recovery
from a mistake, and what each makes worse for a neighbouring task.

Keep the current design on a tie, because users have already learned it.
Decide yourself when the evidence points one way. When options trade real
benefits or it comes down to priorities or taste, show the user the options
and your pick. For a wide spread of ideas, the user can run
`/koodattu-ui-brainstorm`.

## Place things

- The daily action is reachable from the opening screen. The yearly one can
  sit deeper. Hiding something used daily is a fault too.
- Order a list when it opens, then keep rows still while the user works in
  it. A row that jumps after a tap puts the wrong one under the finger.
- Keep what a decision needs beside the decision: the previous weight by the
  weight field, the amount in the cooking step.
- An item that needs attention shows it on the item itself, with its reason.
  When there are several reasons (late, low, never opened), the count and the
  highlight cover all of them, so nothing looks fine that isn't.
- Lead with the name people say ("Washer 2"). A code like WM-02 comes second,
  for matching the label on the real thing.
- Group by what the user means to do. When one thing serves two intentions,
  give it one clear home and a route from the other.
- Several clearly different routes beat two vague ones. Fix overlapping
  labels before removing choices.
- Keep the active account, project, date, or environment visible when
  actions depend on it.
- Returning restores the scroll position, filters, and selection.

## Pick the container

| Need | Use |
|---|---|
| Small change to something visible | Inline editing |
| Details while the list stays in view | Side panel, bottom sheet, or expanding row |
| A short decision that must happen now | Modal dialog |
| Long, multi-step, or linkable work | Its own page |
| A few exclusive options worth comparing | Radio buttons or a segmented control |
| Many known options | A select, with typing to filter when long |
| A setting that applies at once | Switch |
| A choice submitted with a form | Checkbox |
| A rough amount / an exact amount | Slider / number field, or both |

## Keep the decision

When the project has a design document, add the choice in two or three lines:
what won, what lost, and the tradeoff. Otherwise put it in the report. Without
it the next session reopens the question.

Sources: Dow et al., "Parallel Prototyping" (2010); NN/g on interaction cost
and the three-click rule; our design reviews of December 2026.
