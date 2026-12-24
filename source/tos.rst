
.. _tos:

==========================
2026 PLATFORM UPDATES
==========================

In-Car Telemetry Overlay (Beta) - January 2
-------------------------------------------

You can now show **live data from your car** on your stream overlay, updated in real time
while you race: speed, RPM, gear, throttle, brake, water temperature and oil temperature.

* **Connect your telemetry platform:** Podium (AutoSport Labs) is supported today.
* **Add a Telemetry Box** to your custom overlay and choose which tiles to show.
* **Assign your telemetry device** to a stream event: once the event is live, your car's data appears on the overlay.

.. note::
   This feature is in **beta** and available to **Premium** and **Pro** subscribers.

For the full walkthrough, see :ref:`telemetry_overview`.


Watch Room - December 22
------------------------

The new **Watch Room** lets you build displays with multiple live streams (e.g., in-car + main
broadcast) and live timing on one screen, then share a public link so your fans can follow along.

* **Multiple cars:** watch all your in-car streams side by side.
* **Main broadcast + in-car:** put the race's YouTube broadcast next to your in-car video, with live timing and your favorite columns.
* **Watch on a TV:** open a display in its own window and go full screen.
* **Low Latency streams** (Pro only) can be watched side by side in the Watch Room.

.. note::
   The Watch Room is available to **Premium** and **Pro** subscribers.

For the full walkthrough, see :ref:`watch_room`.


Managing your MineA5 camera directly from the portal - August 25
----------------------------------------------------------------

If you own a **MineA5 camera from MineMedia**, you can now connect your MineMedia
(**MLive**) account directly to MyRaces.Live and manage your camera from the same
portal you use for your stream events — no more juggling the MLive app/portal and
the MineA5's own web portal.

Once connected, you can, from the **My Cameras** page:

* See each camera's **live status** (online/offline), **battery level**, and
  **streaming/recording** status.
* Get **automatic validation** of your push-stream configuration, with warnings and
  a one-click **Fix** when something is off.
* **Start/stop** streaming and recording, and edit **audio** and **live streaming**
  settings — with more configuration options on the way.
* Select your MineA5 as the **primary or secondary camera** when scheduling a stream
  event, just like a BYOD camera.

.. note::
   This is **optional** and only relevant for **MineA5** owners. If you use a BYOD
   camera — or prefer to keep using your MineA5 as a BYOD camera — nothing changes
   for you.

We recommend all MineA5 owners connect their account and verify their cameras once,
up front. For the full walkthrough, see :ref:`minea5-mlive-portal`.


Connected YouTube — Automatic Stream Management - April 21st
--------------------------------------------------------------

We are excited to announce a major platform update: **Connected YouTube**.

You can now connect your personal YouTube account directly to MyRaces.Live, and the platform will **automatically create, start, and stop YouTube Live broadcasts** on your channel — no more manual stream key management.

Here's what changed:

* **Connect your YouTube account:** Go to **Stream Destinations > YouTube Channels** in the portal and click **"Connect My YouTube Account"** to link your channel via a secure OAuth authorization.
* **Automatic YouTube Lives:** When your stream event starts, the platform automatically creates a YouTube Live on your connected channel. When the event ends, the live is stopped for you.
* **Visibility control:** Choose whether your YouTube Live is **public, unlisted, or private** when scheduling your stream event.
* **Available to all users:** Connected YouTube is available on all subscription tiers (Free, Premium, and Pro).

.. Important::
    You must have at least one **connected YouTube channel** or one **custom RTMP destination** configured before you can schedule a stream event.

.. Important::
    You may see an "unverified app" warning during the YouTube account connection process. 
    We are actively working to complete the verification with Google, but in the meantime, 
    you can safely proceed with the connection by clicking on "Advanced"
    and then "Go to MyRaces.Live (unsafe)". See `YouTube Integration Privacy Policy <https://www.myraces.live/privacy-policy>`_  
    for more details on what operations we perform on your channel and how we handle your data.

For detailed setup instructions, see :ref:`multistreaming_youtube`.

What happened to the External YouTube Stream Key Field?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The "External YouTube Stream Key" field in the stream event creation/update form has been removed 
but you can still use a YouTube stream key if you prefer to manage your YouTube Lives manually.

To do this, simply save your YouTube stream key as a custom RTMP destination under **Stream Destinations > RTMP Destinations**, 
then select that destination when scheduling your stream event.

What happened to the Watch URL?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The Watch URL and MyRaces.Live-hosted streaming have been retired for new stream events as this is not something we can realistically offer for free. 
If you have past stream events that used a Watch URL, those links will continue to work as long as you do not delete the past stream event from your dashboard.

.. Warning::
    If you have past streams that relied on the Watch URL for replays, **do not delete those past stream events** from your dashboard. Deleting the event will cause the Watch URL to stop working.


Will we ever resume hosting streams on the MyRaces.Live YouTube Channel?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

We are considering our options!

We have submitted a quota increase request to Google for our YouTube channel's live streaming capacity.
If approved, we may bring back streaming to the MyRaces.Live channel as an **opt-in** feature — meaning you could choose to have your stream appear on our channel in addition to your own.
However, we cannot guarantee availability: broadcast slots on our channel will be limited and allocated on a first-come, first-served basis depending on how many streams are already scheduled for that day.


Picture-in-Picture Streaming - April 19
---------------------------------------

If you're running multiple cameras, you can now **combine two video inputs into a single stream**
(e.g., front and rear views). The secondary camera feed is shown as a smaller picture-in-picture
window in the top-right corner of your main stream.

.. note::
   Picture-in-Picture is available to **Premium** and **Pro** subscribers.

For the full walkthrough, see :ref:`picture_in_picture`.
