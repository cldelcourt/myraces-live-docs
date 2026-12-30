.. meta::
   :description: Build a display that shows several live streams and live timing on one screen, ready for a TV or a public link.

.. _watch_room:

========================================================================
Watch Room
========================================================================

*Last Updated: December 23*

This feature is available to **Premium** and **Pro** subscribers.

The Watch Room lets you build displays with multiple live streams (e.g., in-car + main broadcast) and live timing on one screen. You can watch a display on any TV and share a public link with your fans so they can follow along.

* You can create up to 6 displays (e.g., one per TV).
* Each display holds up to 12 boxes: video boxes and one live timing box.
* All your changes are saved automatically.

Use Cases
---------

* **Multiple cars:** if you're streaming multiple cars in the same account, create a display with all your in-car streams side by side.
* **Main broadcast + in-car:** if your race is broadcast on YouTube as well, build a display with the main broadcast next to your in-car video. Optionally, add the live timing on the same display with your favorite columns.

.. figure:: _static/images/watch_room/multi_screen_example_with_live_timing.png
    :align: center
    :width: 90%

    Watch Room example: two in-car streams side by side with live timing

Prerequisites
-------------

* A **Premium** or **Pro** subscription.
* To watch your own streams: a scheduled or live Stream Event (see :ref:`getting_started`).
* To show live timing: a race event to monitor.

.. Note::
    Premium users can watch the YouTube streams of their Stream Events. **Low Latency** streams and the Pro live timing columns are available to Pro users only (see :ref:`low_latency`).

Configuration Steps
-------------------

1. Create a display
~~~~~~~~~~~~~~~~~~~

* Click on **Watch Room** in the side menu (under **Streaming**).
* Click on **"New Display"**.
* Enter a name for your display (e.g., "Pit Wall TV").
* Select the **Aspect Ratio** of the TV you will watch it on (16:9 by default).
* Under **Start From**, pick a starting arrangement (e.g., "2 Videos + Timing"), or copy one of your existing displays.
* Click **"Create Display"**.

.. figure:: _static/images/watch_room/new_display_popup.jpeg
    :align: center
    :width: 60%

    New Display: name, aspect ratio and starting arrangement

.. Tip::
    You can change the name and aspect ratio later by clicking on **"Update"**.

.. figure:: _static/images/watch_room/display_settings_popup.jpeg
    :align: center
    :width: 60%

    Display Settings, opened with the Update button

2. Arrange the boxes
~~~~~~~~~~~~~~~~~~~~

.. figure:: _static/images/watch_room/display_action_buttons.jpeg
    :align: center
    :width: 80%

    The display buttons: Delete, Update, Add, Start Watching and Share Public Link

* Drag a box header to move it.
* Drag a box corner to resize it.
* Click on **"Add"** to add a **Video** box or a **Live Timing** box.
* Click on the delete button of a box to remove it.

.. figure:: _static/images/watch_room/add_dropdown_menu.jpeg
    :align: center
    :width: 40%

    The Add menu: a Video box or the Live Timing box (one per display)

3. Pick a source for each video box
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* Click on **"Choose Source"** in the video box header.
* Select one of your Stream Events and click on its source:

  * **YouTube · <channel>**: the YouTube live stream of that Stream Event on that channel.
  * **Low Latency** or **Low Latency + Overlay** (Pro only): the low latency stream of that Stream Event, without or with your overlay.

* Or paste any YouTube link under **"Add External YouTube Video"** (e.g., the main broadcast of the race).

.. figure:: _static/images/watch_room/choose_a_source_example.jpeg
    :align: center
    :width: 60%

    Choose a Source: paste a YouTube link or pick a source from one of your Stream Events

.. figure:: _static/images/watch_room/video_source_example.jpeg
    :align: center
    :width: 60%

    A video box playing a YouTube stream, with its channel and stream name in the header

.. Note::
    A YouTube box always plays the current part of your Stream Event, even when a long race is split into several YouTube lives.

.. Tip::
    Click on the chat button in a YouTube box header to open the YouTube live chat next to the video.

4. Show live timing
~~~~~~~~~~~~~~~~~~~

* In the live timing box, click on **"Start Monitoring a Race"** and select your race event.
* Switch between **Overall** and **Per Class** in the box header. In Per Class, click on a class to show only that class.
* Click on a column header to sort the table, and drag the edge of a column header to resize it.
* Click on the edit button of the box to choose which columns to show. Click on **"Reset"** to go back to the default columns.
* Click on a row to highlight a car.

.. figure:: _static/images/watch_room/live_timing_edit_columns.jpeg
    :align: center
    :width: 35%

    Choosing the live timing columns

.. Note::
    Sorting and column widths are your own and are not saved: they reset when you reload the page.

5. Watch on a TV
~~~~~~~~~~~~~~~~

* Click on **"Start Watching"** to open the display in its own window.
* Move the window to your TV and double-click on it to go full screen.

The display window follows your changes in the Watch Room. It needs the same browser and login as the Watch Room; use a public link to watch from another device.

6. Share a public link
~~~~~~~~~~~~~~~~~~~~~~

* Click on **"Share Public Link"**.
* Turn on **"Public Link"**.
* Click on **"Copy"** and share the link with your fans.

.. figure:: _static/images/watch_room/share_multi_screen_popup.jpeg
    :align: center
    :width: 60%

    Sharing a display with a public link

Anyone with the link can watch the display without logging in. Your changes (sources, boxes) show up for them right away.

* Turn off **"Public Link"** to stop sharing. Turning it back on reuses the same link.
* Click on **"Reset Link"** to create a new link. The old link stops working right away.

.. Warning::
    Low Latency boxes on a public link are limited to **25 viewers per stream**. Share Low Latency displays with your team and coaches only, and use YouTube displays for social media.

.. Tip::
    Make sure to have a strong and stable internet connection for the device you're watching on, especially for Low Latency streams.
