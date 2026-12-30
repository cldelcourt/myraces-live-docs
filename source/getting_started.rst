.. meta::
   :description: Create your account, connect YouTube and schedule your first test stream on MyRaces.Live.

.. _getting_started:

==================================================================
Scheduling Your First Test Stream
==================================================================

*Last Updated: December 24*

This tutorial will guide you through scheduling a 45-minute test stream event to make sure your streaming equipment works with the platform 
and teach you the basics of managing your stream events from the MyRaces.Live portal.

What you will need
------------------

* A **computer or mobile device** to access the MyRaces.Live portal and manage your stream events.
* **Streaming equipment** to send your live video feed to the platform. (e.g., MineA5, Yi4K+, LiveU Solo, StreamLabs, etc.)
* A **YouTube Account with live streaming enabled**, connected to the MyRaces.Live platform (see `Connecting your YouTube Account`_ below).

.. Note::
    YouTube requires up to 24 hours to activate live streaming on new accounts. Make sure to enable it in advance.

For detailed instructions on how to connect your YouTube account, refer to :ref:`multistreaming_youtube`.

If you're using the **MyRaces.Live streaming kit** with the MineA5 camera, make sure to first follow these tutorials to get familiar with the camera:

* Follow :ref:`minea5-touchscreen` to get familiar with the touch screen interface of the MineA5 camera.
* Follow :ref:`minea5-mlive-portal` to manage your MineA5 directly from the MyRaces.Live portal.
* Follow :ref:`minea5-mlive` to learn how to remotely control your camera using the MLive phone app.

For this test, we recommend using the following streaming settings:

* Resolution: 720p
* Rate: around 2500-2800 kbps
* FPS: 30fps


Creating a new account
----------------------

If you don't have an account yet, follow these steps:

* Open a browser and navigate to `portal.myraces.live <https://portal.myraces.live>`_ 
* Click on **"Sign Up"** to create a new free account.
* A verification email will be sent to your email address. Once your email is verified you can login with your user.

Trouble logging in?
-------------------

.. tip::
   * Make sure you have completed the email verification step. You won't be able to log in until you verify your email address. 
   * Check your spam folder if you don't see the email in your inbox. If you still don't receive the email, please `contact support <mailto:info@myraces.live>`_.
   * Always use your username to login (not your email address). 
   * If you forgot your username or password, use the "Forgot your username or password?" link on the login page to recover your username and/or password.

Adding a new team and drivers
-----------------------------

Creating at least one team and one driver is required before scheduling any stream event. 

* Log in to the `portal.myraces.live <https://portal.myraces.live>`_ 
* Go to **My Teams & Drivers** and click **New Team**.
* On the same page, click **New Driver**.
* Add the new driver to your team with **+ Add driver to this team**.

.. list-table::
   :widths: 50 50
   :header-rows: 0

   * - .. figure:: _static/images/getting_started/add_team.png
        :align: center

        Create a New Team

     - .. figure:: _static/images/getting_started/add_driver.png
        :align: center

        Create a New Driver

.. note::
   The driver name is displayed in the overlay as "FIRSTNAME <FIRST LETTER OF LASTNAME.>". For example: John Doe will be displayed as "JOHN D.". 
   If you want to display the full name, simply enter the full name in the "First Name" field and leave the "Last Name" field empty.


Connecting your YouTube Account
-------------------------------

Before scheduling a stream event, you must have at least one **connected YouTube channel** or one **custom RTMP destination** configured.

Follow the instructions in :ref:`multistreaming_youtube` to connect your YouTube account and link your channel to the platform.

Then come back here to proceed with scheduling your first test stream event!


Connecting your MineMedia (MLive) account
-----------------------------------------

* Follow :ref:`minea5-mlive-portal` to connect your MineMedia (MLive) account to the portal so you can manage your MineA5 camera — check its status, validate its configuration, and control it — without leaving MyRaces.Live.


Scheduling a test stream event
------------------------------

Now, you're ready to schedule your first test stream.

Make sure you have your streaming equipment with you before starting this step and that you know how to configure it to send a stream to a custom RTMP URL.

Using the left side menu, navigate to **My Stream Events**.

.. note::
   **"Schedule a Stream Event"** is only available once you have a team, a driver, a camera and a stream destination.

Click on "Schedule a Stream Event" and complete the form as follows:

* Under "Details":
    * Stream Name: Enter a name for your test stream (e.g., "Test Stream 1"). This name will also be used as the title of the YouTube Live broadcast on your connected channel.
    * Start Time: Leave it as is (current time).
    * End Time: Set it to 45 minutes after the start time.
    * Select Connected Channel(s): Check the box next to your connected YouTube channel.
    * Visibility on your channel(s)?: Select Public, Unlisted, or Private.

.. figure:: _static/images/getting_started/schedule_stream_details.png
        :align: center
        :width: 50%

        Schedule a Stream Event - Details

.. note::
   A channel marked **"Status: NOT ACTIVE!"** needs your attention: its YouTube connection expired or was revoked. Reconnect it under **Stream Destinations > YouTube Channels** (see :ref:`multistreaming_youtube`).

Click on **"Add Overlay"** to move to the next step.

* Under "Overlay":
    * Racing Team: Select your racing team from the dropdown menu
    * Driver: Select the current driver from the dropdown menu
    * Car Number: Enter the car number (this will be displayed in the overlay)
    * Live Timing Source (Optional): leave "Select Event" empty
    * Custom Overlay: leave it to "Default"

Click on **"Add Camera Info"** to move to the next step.

* Under "Camera":
    * Primary Camera: select your camera (e.g., "My Default Camera").

Finally, click on **"Create"**.

On the same page, navigate to the tab called **"Live Events"**.

There, you should see your stream event marked "Started" and its infra status updating from "Down" to "Deploying" (see picture below).

.. figure:: _static/images/getting_started/stream_status_live_deploying.png
        :align: center
        :width: 100%

        Stream Event Status - Deploying


Wait up to 2 minutes until the stream event infra status shows "Ready" (in green). This means the platform is ready to receive your camera stream.

.. figure:: _static/images/getting_started/stream_status_live_ready.png
        :align: center
        :width: 100%

        Stream Event Status - Ready


.. note::
   If the infra status stays in "Deploying" for more than 5 minutes, or if the status changes to "Failed", 
   please `contact support <mailto:info@myraces.live>`_.

Configuring your streaming equipment with the RTMP URL
------------------------------------------------------

While you're waiting for the stream event to be ready, let's find the RTMP URL that you will need to configure in your streaming equipment. 
Every camera and streaming equipment is different, but the general idea is to configure your camera's RTMP URL to the one associated with your stream event.

A MyRaces.Live RTMP URL looks like ``rtmp://1234.myraces.live/1234/cam1`` and is unique to the source camera (ex: "My Default Camera") you selected for your stream event.

There are two locations in the portal where you can find the RTMP URL:

* From the "My Stream Events" page:
    * Click on your live **Stream Event** to expand it (if it's not expanded already).
    * Scroll down to the **"CAMERA CONFIG"** box.
    * Look for the "Full RTMP Address".

* Or, from the "My Cameras" page:
    * Go to **My Cameras**.
    * Find your default camera (or the camera you are using for your test stream event).
    * The full RTMP URL is shown under the camera name.


Equipment Specifics
~~~~~~~~~~~~~~~~~~~

* **For MineA5 cameras:**
    * **Recommended:** connect your MineMedia (MLive) account to the portal first (see :ref:`minea5-mlive-portal`). With all your cameras turned on, bind them, check that there are **no configuration warnings**, and confirm the expected RTMP address is the one set on each camera — so everything is ready before your event, and you can start/monitor the camera from the portal.
    * Refer to the :ref:`minea5-touchscreen` and :ref:`minea5-mlive` tutorials for detailed instructions on how to manually configure the RTMP URL and start streaming from the MineA5 camera.

* **For Yi4K+ cameras:** 
    * Use the **"QR Code for Yi4K+"** button on **My Cameras** or in the **"CAMERA CONFIG"** box.

* **For other equipment (LiveU Solo, Prism Live, StreamLabs):**
    * If a "Stream Key/Code" is required by your equipment, use the short RTMP URL format (e.g., ``rtmp://1234.myraces.live/1234/``) and use ``cam1`` as the **Stream Key**.

Making sure you are "Live"
--------------------------

Scroll down to **"Live Events Health"**, below your stream events, and click **"Refresh"**.

.. figure:: _static/images/getting_started/stream_health_blue_line_up.png
        :align: center
        :width: 100%

        Stream Health - Blue Line Up

The **blue line** represents the stream being sent from the MyRaces.Live platform to your connected YouTube channel and/or custom RTMP destinations.

When there's no camera feed, the MyRaces.Live platform sends a "CAMERA OFFLINE" video feed.


Once your camera starts streaming, the **orange line** representing the input from your camera stream should start spiking up.

.. figure:: _static/images/getting_started/stream_health_orange_line_up.png
        :align: center
        :width: 100%

        Stream Health - Orange Line Up and Blue Line Down


The blue line will then drop and start again (after 15-20 seconds) as the platform switches from the "CAMERA OFFLINE" feed to your live camera feed.

.. figure:: _static/images/getting_started/stream_health_blue_and_orange.png
        :align: center
        :width: 100%

        Stream Health - Both Orange and Blue Lines Up


.. note::
   If the orange line stays at zero, the platform is not receiving video. Check your network connection and the configured RTMP URL for any typos.

.. note::
   If the orange line comes up but the blue line stays at zero after 15-20 seconds, the stream key is usually missing or wrong. The full RTMP URL (URL + key) must end in "/cam1", e.g. "rtmp://1234.myraces.live/1234/cam1".

Where to watch your stream?
---------------------------

Your stream is broadcast to the destination(s) you selected when scheduling the stream event.

If you connected your YouTube channel, your YouTube Live is automatically created and started by the platform. To find the link to your YouTube Live:

* Click on your stream event to expand it.
* Look inside the **"STREAM DESTINATIONS"** box for your connected channel and the YouTube Live link(s).


.. figure:: _static/images/getting_started/where_to_watch.png
        :align: center
        :width: 100%

        Stream Destinations - Where to watch your stream

Change Current Driver
---------------------

To change your current driver in the overlay, select a different driver from the dropdown menu in the "My Team" box.

.. figure:: _static/images/getting_started/stream_status_my_team.png
        :align: center
        :width: 100%

        Team Box with Driver Dropdown


Adding Live Timing
-------------------

Let's see how to add live timing data to your stream overlay.

* Let's use a Race Monitor event as an example:
    * The event we will use is the `Replay - 2015 US Open Masters Max <https://www.race-monitor.com/Live/Race/37820>`_ event.
    * The car number we will use is "625".

* Let's first update the car number in the "My Team" box to "625":
    * Click on the "Edit" icon top right corner of the "My Team" box.
    * Update the car number to "625" and click "Update".

.. figure:: _static/images/getting_started/stream_update_team_form.png
        :align: center
        :width: 60%

        Update Team Info


* Click on the "Edit" icon top right corner of the "OVERLAY TIMING & TELEMETRY" box.

.. figure:: _static/images/getting_started/stream_status_live_timing.png
        :align: center
        :width: 80%

        Overlay Timing & Telemetry Box with Edit Icon

* In the form that opens, search for and select the event called "Replay - 2015 US Open Masters Max"
* Click "Update"

.. figure:: _static/images/getting_started/stream_update_timing_form.png
        :align: center
        :width: 80%

        Live Timing Update Form


Wait for about 15 seconds to see the live timing data in your stream overlay (current flag, lap times, gaps, etc.).

.. figure:: _static/images/telemetry/telemetry_overlay_example.png
        :align: center
        :width: 100%

        Stream with Live Timing Data


Pausing the Test Stream
------------------------

You can pause the stream at any time by clicking on the "Pause" button. 

This will hide the camera feed and overlay a custom text message.

To resume the stream and show the camera feed again, simply click on the "Resume" button.


.. figure:: _static/images/getting_started/stream_actions.png
        :align: center
        :width: 100%

        Stream Actions

.. figure:: _static/images/getting_started/stream_paused.png
        :align: center
        :width: 100%

        Stream Paused Form

.. figure:: _static/images/getting_started/stream_paused_data.png
        :align: center
        :width: 100%

        Paused Video Feed


Ending the Test Stream
----------------------

Unless you extended the end time during the stream creation, the test stream is scheduled to last for 45 minutes. 
Once it reaches the stop time, it automatically stops the YouTube Live on your connected channel, tears down the stream infrastructure, and moves the stream event to "Past Events".

You can always use the **"End Now"** button if you want to end a stream event before the schedule end time.


.. figure:: _static/images/getting_started/stream_status_stopping.png
        :align: center
        :width: 100%

        Stream Event Status - Stopping




