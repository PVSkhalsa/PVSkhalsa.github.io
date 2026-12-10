---
title: "Ads and the subscription that removes them"
slug: "ads-and-subscription"
summary: "Where the banner appears, how it behaves with a screen reader, and the two subscription plans."
order: 22
updated: "10 December 2026"
app_version: "26.12.3"
---

# Ads and the subscription that removes them

Sachkhand Kirtan is free, and a small banner ad at the bottom of the screen pays for it. A subscription removes every ad.

## The banner ad

On the phone, a small banner sits at the bottom of the screen, below the tabs, on every page except the subscription page itself and fullscreen video.

Three things about it matter if you use a screen reader:

- The banner has a visible label, Advertisement, and that label is the first thing in the strip, so you know what you have reached.
- The ad's own content is kept out of the accessibility tree. A screen reader cannot wander into the ad, and nothing inside it can take or trap the focus.
- The strip stays invisible until an ad arrives. If no ad arrives within about twelve seconds, the strip is removed rather than left as an empty box.

The ad is the last item in the reading order, so it does not stand between you and the app.

## Where there are no ads

- On an Android TV or any leanback device.
- In fullscreen video.
- When the subscription is active.

## The subscription

The subscription has two plans:

- Monthly.
- Yearly, which costs less over a year than twelve monthly payments.

Prices are shown in Google Play's own currency and amount for your account when the plans load. If Google Play cannot return a price, the app shows a published fallback price, so the page is never empty.

Payment goes through Google Play, and the subscription is tied to the Google account you buy it with.

## Subscribing

Open Menu and choose Remove ads. The subscription page shows both plans, and either one starts Google Play's own purchase screen. Finish there, and the app confirms with Thank you. Ads are removed.

If Google reports that the payment is pending, the app says so and explains that the ads will be removed once Google confirms the payment.

## The daily offer

Once a day, if you have no subscription, the app can show a short full-screen offer when it starts. It never appears:

- for subscribers,
- on a TV,
- when the app was opened from a channel link, a Hukamnama link or the system shortcut,
- when Google Play has not returned both plans.

The offer has a Close button as its first control, so it is the first thing a screen reader reaches. The yearly plan comes first, with the saving stated plainly against the monthly price. Not now is at the end, and Back closes it.

## Restore purchases and manage the subscription

On the subscription page, Restore purchases checks Google Play for a subscription bought earlier on the same Google account. It reports either Purchases restored. Ads are removed. or No previous subscription was found on this Google account.

Once the subscription is active, the menu item changes from Remove ads to Manage subscription, which opens your subscriptions in Google Play. Cancelling and changing the plan happen there, not in the app.

## If the subscription lapses

The app checks the subscription quietly a few seconds after it starts, so an expired plan brings the ads back without any action from you.

## If billing is unavailable

If Google Play billing cannot open, or the plans are missing, the app says so in plain words and the rest of the app keeps working. Nothing in the app is locked behind the subscription except the removal of ads.

## Get the app

Sachkhand Kirtan is free on Google Play: [https://play.google.com/store/apps/details?id=com.pvskhalsa.app.sachkhandkirtan](https://play.google.com/store/apps/details?id=com.pvskhalsa.app.sachkhandkirtan)

Sachkhand Kirtan is made by the PVS Khalsa team in Punjab, India.
