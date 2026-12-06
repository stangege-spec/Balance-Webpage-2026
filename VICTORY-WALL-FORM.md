# Victory Wall submit form

The "Send your photo" button opens whatever link is in `victoryForm` in `js/links.js`. Two good free options:

**Tally (recommended):** members can upload without signing in to anything. File uploads are included in the free plan.
**Google Forms:** photos land in your Google Drive, but anyone uploading a file has to sign in with a Google account, which stops some people.

## Build it (about 10 minutes, Tally shown)

1. Sign up at tally.so and create a new form titled **Share your victory**.
2. Add a **File upload** question: "Your victory photo". Make it required, allow images only.
3. Optional: a short text question "What's the win?" (for you only; nothing is shown on the site) and an email question so you can say thanks.
4. Add a **Checkbox**, required, with this text:
   > I give Balance by Garrett permission to show this photo on balancebygarrett.coach and on the Victory Wall in the gym. My name will not be posted. I can ask to have it taken down at any time. Everyone in the photo is OK with sharing it.
5. Publish, copy the form link, and paste it between the quotes of `victoryForm:` in `js/links.js`, then commit.
6. In Tally, turn on email notifications so you hear about each new photo.

## Approving a photo

1. Look at the submission. Check the consent box is ticked and the photo is one you're happy to show.
2. Download the photo, then upload it to the `img/victories` folder on GitHub (**Add file → Upload files → Commit changes**).
3. That's it. The site cleans the photo and adds it to the wall, and you can print the same file for the gym wall.
