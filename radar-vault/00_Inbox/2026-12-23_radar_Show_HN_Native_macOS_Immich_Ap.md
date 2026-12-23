---
confidence: low
created: 2026-12-23
published: Tue, 22 Dec 2026 15:53:08 +0000
source: https://semblense.ricobeck.de
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# Show HN: Native macOS Immich App

> Nguồn: https://semblense.ricobeck.de · 📅 Tue, 22 Dec 2026 15:53:08 +0000

Semblense for Immich 
Your Immich library, on your Mac. 
Browse, organize and enjoy your photos and videos in a native macOS app built for your own Immich server. 
Free 3-day trial Download for Mac €12.99 one-time · Buy license 

€12.99 · Coming soon 

Requires macOS 26 or later 
Join the beta on TestFlight Feedback is welcome via TestFlight or email . 

Browse and find 
Explore your library by date, place, person or media type. Find a specific image with Immich search. 

Make it yours 
Arrange photos in albums, rate your images, manage favorites and inspect capture details in your Immich library. 

Enjoy and share 
Enjoy fullscreen slideshows with the Ken Burns effect, smooth crossfades and music. Browse cached photos offline and export images in the size you need. 

Exploring Semblense 
Get acquainted with the workspace, then learn how to organize, find and share your photographs. Follow along with the sample library or connect your own server. 

Chapter 1 · Getting started 
Finding your way around 
Semblense has three main areas. The sidebar is where you choose what to browse, the viewer displays your photos and videos, and the inspector reveals information about the selected item. 
Sidebar Choose a collection 

Viewer View and explore the selected photo 

Inspector Camera, file and location details 

Connect to your Immich server 
If you're new to Immich, follow the installation guide to set up your own server first. 
In Immich, open Account Settings → API Keys and create a key for Semblense. 
Enter your Immich server address and API key on the welcome screen, then click Connect . 
Once the library has loaded, start browsing. Change the connection later in Settings → Account . 
For browsing and exporting, grant album.read , asset.read , asset.view , asset.download and user.read . Semblense uses Immich 3.2 or later. You can also choose Explore Sample Library to try the app without an account. 
To view a photograph 
Click Library in the sidebar. 
Double-click any thumbnail to open the photo in the viewer. 
Click the inspector button at the right of the toolbar to see the photo's capture information. 
Tip · Press the Left or Right Arrow key to move to the previous or next photo. Use two fingers on the trackpad to zoom and pan around your image. 

Useful keyboard shortcuts 

| Show or hide the inspector | ⌘ I |
|---|---|
| Fit the photo to the viewer | ⌘ 0 |
| Zoom in or out | ⌘ + ⌘ − |
| Return to the grid | Esc |
| Search the library | ⌘ F |
| Refresh the library | ⌘ R | 
Chapter 2 · Library and search 
Find the photo you are looking for 
Use the thumbnail slider to change the size of your grid. Switch between square and full-image thumbnails in the View menu, and choose a weekly or monthly grouping, capture-date order, filename or rating. 
Search results appear in the same grid you use for browsing. To narrow your search 
Press ⌘ F and enter a description, such as mountains . 
Click the magnifying glass in the search field to open search options. 
Choose how Immich should interpret your search. Add people, date, place, media and camera filters, then click Search . 
Results Browse matching media 

Search options Choose the search type and filters 

View search results on the map 
With a search active, click Places in the sidebar or Show Results on Map in the toolbar. All matching photos and videos with capture coordinates appear on the map, including results from additional pages. Click Show Search Results to return to the full result grid. Your search and filters stay active. 
Tip · Context search uses Immich Smart Search when enabled. Use File Name, Description, Full Path or OCR when you know what text to look for. Filters also work without a search term. 

Chapter 3 · Albums and favorites 
Organize your photographs 
Albums, favorite flags and star ratings live in Immich. Select several items with Command-click, or Shift-click to select a range. 
Open an album from its cover in the sidebar. Import photos from your Mac 
Choose File → Import Photos… ( ⇧ ⌘ I ) and select one or more images, or drag image files from Finder into Library. Import while viewing an album, or drop files onto an album in the sidebar, to add them to that album. Semblense uploads the original files and reuses assets that Immich identifies as duplicates. 
Grant asset.upload to import photos and albumAsset.create to add imported photos to albums. 
To create an album from the selection 
Select the photos and videos you would like to include. 
Choose Album → New Album from Selection , or press ⌘ N . 
Enter an album name and confirm. Semblense opens your new album. 
Drag additional items onto an album in the sidebar. To remove an item from an album, select it and press Delete. The media remains in your library. Use the album's context menu to rename it, remove duplicates or delete the album. 
Favorites provides quick access to the photographs you love. Favorites and ratings 
Click the heart in the viewer or press . to mark the displayed photo as a favorite. 
Use star ratings to organize and revisit your best photographs. With ratings enabled in Immich, rate selected photos from one to five stars using the Photo → Rating menu, the inspector or the number keys 1 through 5 . Choose View → Show Thumbnail Ratings to display stars in the grid, or View → Sort By → Rating to bring your highest-rated images together. 
Tip · Right-click a photo within an album and choose Set as Album Cover to personalize its sidebar thumbnail. 
For album changes, grant album.create , album.update , albumAsset.create , albumAsset.delete and album.delete as needed. 

Chapter 4 · People and places 
Explore your memories by location 
Photos with capture coordinates appear on the Places map. The map uses Apple Maps and groups nearby items together as you zoom out. 
Map style Choose the map appearance 

Sidebar Choose a collection 

Photo clusters Click to browse local photos 

Zoom Change the map scale 

To browse photos on the map 
Click Places in the sidebar. The first visit builds a local index from Immich. 
Pan and zoom the map, or search for a place. 
Click a cluster or choose Items in View to see the photos in that area. 
Find people in your photographs 
Click People and open a person's portrait to browse their media. Right-click a portrait to name or rename that person. In the photo inspector, hover over a person's row to highlight their face on the photo. The inspector also displays recognized text when OCR results are available. 
Browse a partner's library 
Open a partner's stream in the sidebar. Manage incoming and outgoing sharing in Settings → Partners . Photo Info identifies the owner of a shared photo. 
Tip · For photos missing a location, select them, choose Photo → Manage Location… and pick a point on the map. This requires the Immich asset.update permission. 

Chapter 5 · Editing photographs 
Crop and rotate your photographs 
The editor gives you orientation and crop controls in the right-hand inspector. Your edits sync to Immich while the original file remains available for download. 
Cancel Leave the editor 

Crop area Drag its edges and corners 

Editing inspector Orientation and aspect ratio 

To crop a photo 
Open a photograph and choose Photo → Edit Photo . 
Pick an aspect ratio in the inspector, then drag the crop handles to frame your composition. 
Click the checkmark in the toolbar or press ⌘ S to save. 
Tip · Reset Changes returns to the last saved adjustments. Revert to Original clears the current edits when saved. Export Originals downloads the original asset. 
Editing requires asset.edit.get , asset.edit.create and asset.edit.delete for reverting edits. 

Chapter 6 · Playback 
Give your photographs the whole screen 
Open a photo and press ⇧ ⌘ F to enter media fullscreen. Use the window’s green control to make the app itself fullscreen. Open a video to play it with native playback controls. 
Use the viewer's toolbar to zoom, enter media fullscreen or export the photo. To play a slideshow 
Choose an album in the sidebar, then choose Album → Play Slideshow . 
While viewing, press Space to pause or resume. Use the arrow keys to browse and press ⌘ I to see capture information. 
Press Escape to return to browsing. 
Open a Memory to play its photographs and videos as a fullscreen story. Ken Burns and slideshow transitions 
During slideshow playback, the Ken Burns effect uses gentle panning and zooming to fill the screen and frame detected faces. Smooth crossfades blend one photograph into the next. In Settings → Playback , adjust the display and crossfade durations or turn the Ken Burns effect off. By default, photos display for seven seconds with a two-second crossfade. 
Three sample-library photographs with Semblense’s Ken Burns motion and continuous crossfades. Add music to an album 
In Settings → Music , connect Jellyfin, Music Assistant, Navidrome or Apple Music. Right-click an album and choose Slideshow Music… ; select a connected service, preview a song or playlist and save your selection. 
Tip · Choose a different soundtrack for each album to suit its mood. 

Chapter 7 · Exporting and offline browsing 
Share your photos in the right format 
Semblense can export the original files individually or as a batch, and create smaller copies for sharing. 
To export a selection 
Select the items in any grid or open a single photo in the viewer. 
Choose Photo → Export Originals ( ⇧ ⌘ E ), or choose Export Resized… for JPEG copies at a selected maximum size. 
Choose the destination folder. 
For stacked RAW + JPEG pairs, pick the format when exporting originals. You can drag photos directly from the grid to Finder or other apps. 
Browse offline 
Thumbnails, previously viewed photo previews and metadata are cached locally. When your server is unavailable, you can continue browsing that cached content. Open a video and use Download for Offline Playback to save a playable copy. Downloading new originals requires a connection. 
Tip · Choose Export Resized… and use a 2048-pixel copy for sharing large images over a messaging service. 

Available in the direct edition · €4.99/month or €39.99/year to save full-resolution RAW edits 
Developing RAW photographs 
Develop camera originals on your Mac, shape light and color, and save a new JPEG to Immich while preserving the original RAW file. 

Chapter 1 · Getting started 
Open the RAW editor 
Develop supported camera RAW files in Semblense, including originals associated with RAW + JPEG pairs in your library. The editor processes the camera data locally on your Mac and shows your adjustments in a dedicated dark workspace. 
The development workspace brings together the photo canvas, histogram and adjustment inspector. To develop a photograph 
Choose RAW under Media Types, or select a RAW + JPEG pair in your library. 
Choose Photo → Develop… or press ⌥ ↩ . Semblense downloads and caches the RAW original as needed. 
Use the top of the inspector to switch between the RGB histogram, brightness histogram and EXIF capture details. 
RAW development requires an online Immich connection, a supported camera RAW format and ownership of the original. In addition to browsing and downloading permissions, grant asset.upload , asset.update , stack.read and stack.create to the API key. 
Chapter 2 · Light and color 
Bring out the photograph 
Use the upper adjustment controls to set exposure, contrast, highlights, shadows, whites and blacks. Recover Highlights is available for compatible originals. Watch the histogram while you work and enable Clipping Warnings above the canvas to identify lost highlight or shadow detail. 
Start with automatic correction 
Click the wand in the toolbar or choose Photo → Auto Correct ( ⌥ ⌘ A ). 
Refine its light and color adjustments using the inspector. Drag a slider, enter a numeric value, or click the arrows beside it for small steps. 
Set white balance and refine the tones 
Choose Color to adjust temperature, tint, vibrance and saturation. Select As Shot to restore the camera's white balance, Auto to estimate white balance independently of the light adjustments, or one of the lighting presets. Click Pick Neutral Point to sample a neutral gray or white area. In Curve , choose the composite RGB curve or a red, green or blue channel. Click the curve to add a point, drag it to change the input and output values, and press Delete to remove an interior point. 
Tip · Use ⌘ Z to undo an adjustment. Each group has its own reset action, and Reset Changes restores the entire draft. 

Chapter 3 · Crop and finishing 
Refine the composition and detail 
Choose a crop aspect and guide grid, then frame the image using the handles. Crop and straighten 
Choose Crop in the finishing tools or click the crop icon above the canvas. 
Choose an aspect ratio and a guide grid. Drag the edges and corners or enter exact crop values. 
Adjust Straighten up to 45° in either direction and use the orientation buttons to rotate or flip the photograph. 
Vignette and detail 
Use Vignette to darken or lighten the edges and control midpoint, roundness and feathering. In Detail , adjust sharpness, radius, detail and masking. Use luminance and color noise reduction and lens correction where supported by your RAW file. 

Chapter 4 · Compare and inspect 
Check your adjustments 
Switch between the original and developed previews using the controls below the canvas. Choose the middle Compare control and drag the divider to examine the difference between the two renderings. 
The split comparison lets you see changes in light and color across the same photograph. Inspect fine detail with the loupe 
Click the magnifying glass in the toolbar or press L to show the loupe. 
Drag the loupe to inspect a detail and use its magnification menu to choose 100%, 200% or 400%. 
Switch between the adjusted image and the RAW rendering with the loupe's source control or press ⌥ L . 
Combine the loupe with the zoom slider and detail controls to judge sharpness and noise. Tip · Use the Canvas Background menu in the toolbar to change the surround when judging bright or dark photographs. 

Chapter 5 · Save to Immich 
Save a developed JPEG 
You can explore the development tools before subscribing. Saving a developed JPEG requires a Develop subscription. Semblense renders the JPEG on your Mac and uploads it to Immich, where it is linked to the RAW original in a stack. Your original RAW file is preserved. 
Click the checkmark in the toolbar or choose Photo → Save JPEG… ( ⌘ S ). 
Enter a filename and choose the JPEG quality and color space (sRGB or Display P3). 
Choose whether to use the developed JPEG as the stack cover and preserve capture metadata. 
Click Save JPEG to upload and link the result in Immich. 
If linking fails after the upload, use Retry Linking. To leave without saving, click Cancel or press Escape and confirm discarding your changes when prompted. 

Explore the sample library 
The included library features 28 curated photographs and a short sample video. Take it for a spin on the welcome screen, with or without an Immich account. All the photographs shown on this site are genuine camera captures, with no AI-generated imagery. 
Mountains ★★★★★ Architecture ★★★★ Morning light ★★★★ Structures ★★★★ Landscapes ★★★★ Color and form ★★★★★ Quiet places ★★★★★ After dark ★★★★ Cityscapes ★★★★ Nature ★★★★ Details ★★★★ Above the clouds ★★★★ 

About Immich 
Immich is a free, open-source platform for backing up, organizing, searching and sharing your photos and videos on your own server. Semblense is an independent macOS client for Immich. If you're new to Immich, follow the installation guide to set up your own server. If you enjoy using Immich, please consider supporting its continued development by purchasing an optional lifetime product key directly from the Immich team.