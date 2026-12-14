# Testing

`next-week` was run once, on 14 December 2026, by a fresh Claude agent that was given only the skill's folder and the
words `/next-week`, on PostWharf's own account. It could read and check posts, and was not allowed to schedule, save or
upload anything, so it stopped at "Shall I schedule it?".

**Returned:** what worked over 33 posts from 30 October to 11 December, a week of seven posts with a caption for each
network, and the list of files it needed. Every figure matched a separate count of the raw data, and every claim about
another company's product was read on that company's own help page.

**Found and fixed:**
- The script hid every network whose posts get few views. Two of the clearest results on the account were there. Each
  network now gets its table, its best posts and a warning, and nothing on a small network is called more than an early
  sign.
- A network that reports 0 for every post was shown as a result. It is now named as not reporting.
- All the winners were recent, so part of the gap was the account growing. Each group is now also compared with the
  other posts of the same weeks. On this account that took one gap from 3.9 times to 3.1.
- Captions and figures arrive together, so "sort the posts before you see a figure" could not be kept. The posts are
  now sorted from the queue, which holds no figures.
- The answer ran to about 4,250 words. It now shows the plan and one day's captions, and puts the rest in a file.
- Nobody was told that a post with no file becomes a draft, and that a draft does not go out by itself.
- Finished drafts were ignored. They are now used first, after their prices and dates are checked.
- The rules for the week contradicted each other, and could leave a week with nothing about what the user sells.

**Then the yes, the same evening, as drafts only.** On the owner's go-ahead all seven posts were saved with one
`schedule_many` call and `draft: true`: seven created, none refused, each with its time, its two tags and a caption per
network. None had a file, so none was scheduled. A last read of the help pages found one caption that told YouTube
channels already earning that their place was safe, and left out the condition that they stay active. The caption was
fixed first, and the skill now says to read the conditions.

**Not tested:** uploading a file, scheduling a post for real, and turning one of these drafts into a scheduled post. The
skill was not run again by a fresh agent after these fixes; the script was, on the same data.

The script was run on Python 3 on macOS.
