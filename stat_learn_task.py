#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
This experiment was created using PsychoPy3 Experiment Builder (v2025.1.1),
    on March 25, 2026, at 18:06
If you publish work using this script the most relevant publication is:

    Peirce J, Gray JR, Simpson S, MacAskill M, Höchenberger R, Sogo H, Kastman E, Lindeløv JK. (2019) 
        PsychoPy2: Experiments in behavior made easy Behav Res 51: 195. 
        https://doi.org/10.3758/s13428-018-01193-y

"""

# --- Import packages ---
from psychopy import locale_setup
from psychopy import prefs
from psychopy import plugins
plugins.activatePlugins()
prefs.hardware['audioLib'] = 'ptb'
from psychopy import sound, gui, visual, core, data, event, logging, clock, colors, layout, hardware
from psychopy.tools import environmenttools
from psychopy.constants import (
    NOT_STARTED, STARTED, PLAYING, PAUSED, STOPPED, STOPPING, FINISHED, PRESSED, 
    RELEASED, FOREVER, priority
)

import numpy as np  # whole numpy lib is available, prepend 'np.'
from numpy import (sin, cos, tan, log, log10, pi, average,
                   sqrt, std, deg2rad, rad2deg, linspace, asarray)
from numpy.random import random, randint, normal, shuffle, choice as randchoice
import os  # handy system and path functions
import sys  # to get file system encoding

import psychopy.iohub as io
from psychopy.hardware import keyboard

# --- Setup global variables (available in all functions) ---
# create a device manager to handle hardware (keyboards, mice, mirophones, speakers, etc.)
deviceManager = hardware.DeviceManager()
# ensure that relative paths start from the same directory as this script
_thisDir = os.path.dirname(os.path.abspath(__file__))
# store info about the experiment session
psychopyVersion = '2025.1.1'
expName = 'stat_learn_task'  # from the Builder filename that created this script
expVersion = ''
# a list of functions to run when the experiment ends (starts off blank)
runAtExit = []
# information about this experiment
expInfo = {
    'participant': '',
    'age': '',
    'gender': '',
    'handedness': '',
    'date|hid': data.getDateStr(),
    'expName|hid': expName,
    'expVersion|hid': expVersion,
    'psychopyVersion|hid': psychopyVersion,
}

# --- Define some variables which will change depending on pilot mode ---
'''
To run in pilot mode, either use the run/pilot toggle in Builder, Coder and Runner, 
or run the experiment with `--pilot` as an argument. To change what pilot 
#mode does, check out the 'Pilot mode' tab in preferences.
'''
# work out from system args whether we are running in pilot mode
PILOTING = core.setPilotModeFromArgs()
# start off with values from experiment settings
_fullScr = True
_winSize = [1440, 900]
# if in pilot mode, apply overrides according to preferences
if PILOTING:
    # force windowed mode
    if prefs.piloting['forceWindowed']:
        _fullScr = False
        # set window size
        _winSize = prefs.piloting['forcedWindowSize']
    # replace default participant ID
    if prefs.piloting['replaceParticipantID']:
        expInfo['participant'] = 'pilot'

def showExpInfoDlg(expInfo):
    """
    Show participant info dialog.
    Parameters
    ==========
    expInfo : dict
        Information about this experiment.
    
    Returns
    ==========
    dict
        Information about this experiment.
    """
    # show participant info dialog
    dlg = gui.DlgFromDict(
        dictionary=expInfo, sortKeys=False, title=expName, alwaysOnTop=True
    )
    if dlg.OK == False:
        core.quit()  # user pressed cancel
    # return expInfo
    return expInfo


def setupData(expInfo, dataDir=None):
    """
    Make an ExperimentHandler to handle trials and saving.
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    dataDir : Path, str or None
        Folder to save the data to, leave as None to create a folder in the current directory.    
    Returns
    ==========
    psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    """
    # remove dialog-specific syntax from expInfo
    for key, val in expInfo.copy().items():
        newKey, _ = data.utils.parsePipeSyntax(key)
        expInfo[newKey] = expInfo.pop(key)
    
    # data file name stem = absolute path + name; later add .psyexp, .csv, .log, etc
    if dataDir is None:
        dataDir = _thisDir
    filename = u'data/%s_%s_%s' % (expInfo['participant'], expName, expInfo['date'])
    # make sure filename is relative to dataDir
    if os.path.isabs(filename):
        dataDir = os.path.commonprefix([dataDir, filename])
        filename = os.path.relpath(filename, dataDir)
    
    # an ExperimentHandler isn't essential but helps with data saving
    thisExp = data.ExperimentHandler(
        name=expName, version=expVersion,
        extraInfo=expInfo, runtimeInfo=None,
        originPath='C:\\Users\\fpupillo\\OneDrive - Tilburg University\\Projects\\Language_prediction\\prediction_error_language\\stat_learn_task\\stat_learn_task.py',
        savePickle=True, saveWideText=True,
        dataFileName=dataDir + os.sep + filename, sortColumns='time'
    )
    thisExp.setPriority('thisRow.t', priority.CRITICAL)
    thisExp.setPriority('expName', priority.LOW)
    # return experiment handler
    return thisExp


def setupLogging(filename):
    """
    Setup a log file and tell it what level to log at.
    
    Parameters
    ==========
    filename : str or pathlib.Path
        Filename to save log file and data files as, doesn't need an extension.
    
    Returns
    ==========
    psychopy.logging.LogFile
        Text stream to receive inputs from the logging system.
    """
    # set how much information should be printed to the console / app
    if PILOTING:
        logging.console.setLevel(
            prefs.piloting['pilotConsoleLoggingLevel']
        )
    else:
        logging.console.setLevel('debug')
    # save a log file for detail verbose info
    logFile = logging.LogFile(filename+'.log')
    if PILOTING:
        logFile.setLevel(
            prefs.piloting['pilotLoggingLevel']
        )
    else:
        logFile.setLevel(
            logging.getLevel('debug')
        )
    
    return logFile


def setupWindow(expInfo=None, win=None):
    """
    Setup the Window
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    win : psychopy.visual.Window
        Window to setup - leave as None to create a new window.
    
    Returns
    ==========
    psychopy.visual.Window
        Window in which to run this experiment.
    """
    if PILOTING:
        logging.debug('Fullscreen settings ignored as running in pilot mode.')
    
    if win is None:
        # if not given a window to setup, make one
        win = visual.Window(
            size=_winSize, fullscr=_fullScr, screen=0,
            winType='pyglet', allowGUI=True, allowStencil=True,
            monitor='testMonitor', color=[0,0,0], colorSpace='rgb',
            backgroundImage='', backgroundFit='none',
            blendMode='avg', useFBO=True,
            units='height',
            checkTiming=False  # we're going to do this ourselves in a moment
        )
    else:
        # if we have a window, just set the attributes which are safe to set
        win.color = [0,0,0]
        win.colorSpace = 'rgb'
        win.backgroundImage = ''
        win.backgroundFit = 'none'
        win.units = 'height'
    if expInfo is not None:
        # get/measure frame rate if not already in expInfo
        if win._monitorFrameRate is None:
            win._monitorFrameRate = win.getActualFrameRate(infoMsg='Attempting to measure frame rate of screen, please wait...')
        expInfo['frameRate'] = win._monitorFrameRate
    win.hideMessage()
    if PILOTING:
        # show a visual indicator if we're in piloting mode
        if prefs.piloting['showPilotingIndicator']:
            win.showPilotingIndicator()
        # always show the mouse in piloting mode
        if prefs.piloting['forceMouseVisible']:
            win.mouseVisible = True
    
    return win


def setupDevices(expInfo, thisExp, win):
    """
    Setup whatever devices are available (mouse, keyboard, speaker, eyetracker, etc.) and add them to 
    the device manager (deviceManager)
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window in which to run this experiment.
    Returns
    ==========
    bool
        True if completed successfully.
    """
    # --- Setup input devices ---
    ioConfig = {}
    
    # Setup iohub keyboard
    ioConfig['Keyboard'] = dict(use_keymap='psychopy')
    
    # Setup iohub experiment
    ioConfig['Experiment'] = dict(filename=thisExp.dataFileName)
    
    # Start ioHub server
    ioServer = io.launchHubServer(window=win, **ioConfig)
    
    # store ioServer object in the device manager
    deviceManager.ioServer = ioServer
    
    # create a default keyboard (e.g. to check for escape)
    if deviceManager.getDevice('defaultKeyboard') is None:
        deviceManager.addDevice(
            deviceClass='keyboard', deviceName='defaultKeyboard', backend='iohub'
        )
    if deviceManager.getDevice('key_resp_inst') is None:
        # initialise key_resp_inst
        key_resp_inst = deviceManager.addDevice(
            deviceClass='keyboard',
            deviceName='key_resp_inst',
        )
    # create speaker 'sample_sound'
    deviceManager.addDevice(
        deviceName='sample_sound',
        deviceClass='psychopy.hardware.speaker.SpeakerDevice',
        index=-1,
        resample='True',
        latencyClass=1,
    )
    # create speaker 'sound_pract_trunc'
    deviceManager.addDevice(
        deviceName='sound_pract_trunc',
        deviceClass='psychopy.hardware.speaker.SpeakerDevice',
        index=-1,
        resample='True',
        latencyClass=1,
    )
    # create speaker 'sound_target_info'
    deviceManager.addDevice(
        deviceName='sound_target_info',
        deviceClass='psychopy.hardware.speaker.SpeakerDevice',
        index=-1,
        resample='True',
        latencyClass=1,
    )
    # create speaker 'sound_pract_trunc_2'
    deviceManager.addDevice(
        deviceName='sound_pract_trunc_2',
        deviceClass='psychopy.hardware.speaker.SpeakerDevice',
        index=-1,
        resample='True',
        latencyClass=1,
    )
    # create speaker 'Syllable'
    deviceManager.addDevice(
        deviceName='Syllable',
        deviceClass='psychopy.hardware.speaker.SpeakerDevice',
        index=-1,
        resample='True',
        latencyClass=1,
    )
    if deviceManager.getDevice('key_resp') is None:
        # initialise key_resp
        key_resp = deviceManager.addDevice(
            deviceClass='keyboard',
            deviceName='key_resp',
        )
    if deviceManager.getDevice('repeat_practice_resp') is None:
        # initialise repeat_practice_resp
        repeat_practice_resp = deviceManager.addDevice(
            deviceClass='keyboard',
            deviceName='repeat_practice_resp',
        )
    # return True if completed successfully
    return True

def pauseExperiment(thisExp, win=None, timers=[], currentRoutine=None):
    """
    Pause this experiment, preventing the flow from advancing to the next routine until resumed.
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window for this experiment.
    timers : list, tuple
        List of timers to reset once pausing is finished.
    currentRoutine : psychopy.data.Routine
        Current Routine we are in at time of pausing, if any. This object tells PsychoPy what Components to pause/play/dispatch.
    """
    # if we are not paused, do nothing
    if thisExp.status != PAUSED:
        return
    
    # start a timer to figure out how long we're paused for
    pauseTimer = core.Clock()
    # pause any playback components
    if currentRoutine is not None:
        for comp in currentRoutine.getPlaybackComponents():
            comp.pause()
    # make sure we have a keyboard
    defaultKeyboard = deviceManager.getDevice('defaultKeyboard')
    if defaultKeyboard is None:
        defaultKeyboard = deviceManager.addKeyboard(
            deviceClass='keyboard',
            deviceName='defaultKeyboard',
            backend='ioHub',
        )
    # run a while loop while we wait to unpause
    while thisExp.status == PAUSED:
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=['escape']):
            endExperiment(thisExp, win=win)
        # dispatch messages on response components
        if currentRoutine is not None:
            for comp in currentRoutine.getDispatchComponents():
                comp.device.dispatchMessages()
        # sleep 1ms so other threads can execute
        clock.time.sleep(0.001)
    # if stop was requested while paused, quit
    if thisExp.status == FINISHED:
        endExperiment(thisExp, win=win)
    # resume any playback components
    if currentRoutine is not None:
        for comp in currentRoutine.getPlaybackComponents():
            comp.play()
    # reset any timers
    for timer in timers:
        timer.addTime(-pauseTimer.getTime())


def run(expInfo, thisExp, win, globalClock=None, thisSession=None):
    """
    Run the experiment flow.
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    psychopy.visual.Window
        Window in which to run this experiment.
    globalClock : psychopy.core.clock.Clock or None
        Clock to get global time from - supply None to make a new one.
    thisSession : psychopy.session.Session or None
        Handle of the Session object this experiment is being run from, if any.
    """
    # enter 'rush' mode (raise CPU priority)
    if not PILOTING:
        core.rush(enable=True)
    # mark experiment as started
    thisExp.status = STARTED
    # make sure window is set to foreground to prevent losing focus
    win.winHandle.activate()
    # make sure variables created by exec are available globally
    exec = environmenttools.setExecEnvironment(globals())
    # get device handles from dict of input devices
    ioServer = deviceManager.ioServer
    # get/create a default keyboard (e.g. to check for escape)
    defaultKeyboard = deviceManager.getDevice('defaultKeyboard')
    if defaultKeyboard is None:
        deviceManager.addDevice(
            deviceClass='keyboard', deviceName='defaultKeyboard', backend='ioHub'
        )
    eyetracker = deviceManager.getDevice('eyetracker')
    # make sure we're running in the directory for this experiment
    os.chdir(_thisDir)
    # get filename from ExperimentHandler for convenience
    filename = thisExp.dataFileName
    frameTolerance = 0.001  # how close to onset before 'same' frame
    endExpNow = False  # flag for 'escape' or other condition => quit the exp
    # get frame duration from frame rate in expInfo
    if 'frameRate' in expInfo and expInfo['frameRate'] is not None:
        frameDur = 1.0 / round(expInfo['frameRate'])
    else:
        frameDur = 1.0 / 60.0  # could not measure, so guess
    
    # Start Code - component code to be run after the window creation
    
    # --- Initialize components for Routine "Intro" ---
    # Run 'Begin Experiment' code from code
    # participant ID
    ID = int(expInfo['participant'])
    
    # if it is eve participants' ID,reward, ortherwise, no reward
    #if  ID % 2==0: # even id, reward condition
    #    rew_cond = 1
    #else:
    #    rew_cond = 0
        
        
    # create a series of 1 and 0 to recreate the feedback condition 
    # see "condition" file. 1 = feedback; 2 = no_feedback
    series = [1,1,0,0] * 100
    
    # add a zero because Python starts to count from 0
    
    # current feedback condition = 
    feedback_cond = series[ID-1]
    print(feedback_cond)
    
    if feedback_cond ==1:
       feedb_instr_go = 1
       pos_feedback = "thumb_up.png"
       neg_feedback = "thumb_down.png"
    if feedback_cond ==0 :
       feedb_instr_go = 0
       pos_feedback = "empty.png"
       neg_feedback = "empty.png"
    
    # create the male vs female - odd = male, even = female
    if ID %2 ==1:
        stimuli_list = "general_stimuli_list_female.csv"
        sample_sound = "sel_sounds/female/za.mp3"
        sample_syll = "du"
        practice_stream = "practice_stream_female.csv"
        practice_stream_trunc = "practice_stream_female_trunc.csv"
        target_syll_path = "sel_sounds/female/"  
    else:
        stimuli_list = "general_stimuli_list_male.csv"
        sample_sound = "sel_sounds/male/be.mp3"
        sample_syll = "be"
        practice_stream = "practice_stream_male.csv"
        practice_stream_trunc = "practice_stream_male_trunc.csv"
        target_syll_path = "sel_sounds/male/"  
    
    
    print("the stimuli list is " + stimuli_list)
    print("tsample sound is " + sample_sound)
    print("practice_stream_trunc sound is " + practice_stream_trunc)
    
    
    # Run 'Begin Experiment' code from param_question
    # set up the parameters for the questionnaires
    # first, import the questionnaires
    import pandas as pd
    
    # participant ID
    ID = int(expInfo['participant'])
    
    list_file = 'list_files/subjects/'+ str(ID) + '/list_order.csv'
    questionnaire_file_path = 'questionnaires.csv'
    
    # read the file
    questionnaire_file = pd.read_csv(questionnaire_file_path)
    
    Questionnaires = questionnaire_file['questionnaires']
    print(Questionnaires)
    
    coor_x1 = -0.6
    coor_x2 = -0.2
    coor_x3 = 0.2
    coor_x4 = 0.6
    
    coor_y1 = -0.2
    coor_y2 = -0.2
    coor_y3 = -0.2
    coor_y4 = -0.2
    
    quest1 = "1 = Disagree strongly"
    quest2 = "2 = Disagree somewhat"
    quest3 = "3 = Agree somewhat"
    quest4 = "4 = Agree strongly"
    
    
    # Run 'Begin Experiment' code from param_question_2
    # set up the parameters for the questionnaires
    # first, import the questionnaires
    import pandas as pd
    
    # participant ID
    ID = int(expInfo['participant'])
    
    questionnaire_file_path =  'questionnaires.csv'
    
    # read the file
    questionnaire_file = pd.read_csv(questionnaire_file_path)
    
    Questionnaires = questionnaire_file['questionnaires']
    #print(Questionnaires)
    
    coor_x1 = -0.6
    coor_x2 = -0.2
    coor_x3 = 0.2
    coor_x4 = 0.6
    coor_x5 = 1
    
    coor_y1 = -0.2
    coor_y2 = -0.2
    coor_y3 = -0.2
    coor_y4 = -0.2
    coor_y5 = -0.2
    
    quest1 = "1 = Disagree strongly"
    quest2 = "2 = Disagree somewhat"
    quest3 = "3 = Agree somewhat"
    quest4 = "4 = Agree strongly"
    
    
    
    # --- Initialize components for Routine "Welcome_message" ---
    image = visual.ImageStim(
        win=win,
        name='image', 
        image='tilburg-university7000.jpg', mask=None, anchor='center',
        ori=0.0, pos=(0, 0.25), draggable=False, size=(0.5, 0.28),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=0.0)
    text_5 = visual.TextStim(win=win, name='text_5',
        text='Welcome to this study!\n\n\n\nPlease click HERE with the mouse to continue!',
        font='Open Sans',
        pos=(0, -0.1), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    mouse = event.Mouse(win=win)
    x, y = [None, None]
    mouse.mouseClock = core.Clock()
    
    # --- Initialize components for Routine "Instr_1" ---
    Instr_text_1 = visual.TextStim(win=win, name='Instr_text_1',
        text='In this task, you will hear a sequence of syllables played in rapid succession. \n\n',
        font='Open Sans',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    key_resp_inst = keyboard.Keyboard(deviceName='key_resp_inst')
    Instr_text_2 = visual.TextStim(win=win, name='Instr_text_2',
        text='Please click HERE to continue',
        font='Open Sans',
        pos=(0, -0.4), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    Instr_1_click = event.Mouse(win=win)
    x, y = [None, None]
    Instr_1_click.mouseClock = core.Clock()
    
    # --- Initialize components for Routine "Instr_2" ---
    Instr_2_text_1 = visual.TextStim(win=win, name='Instr_2_text_1',
        text='One syllable will sound like the following:\n\n',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    sample_sound = sound.Sound(
        'A', 
        secs=-1, 
        stereo=True, 
        hamming=True, 
        speaker='sample_sound',    name='sample_sound'
    )
    sample_sound.setVolume(1.0)
    Instr_2_text_2 = visual.TextStim(win=win, name='Instr_2_text_2',
        text='Please click HERE to continue',
        font='Open Sans',
        pos=(0, -0.4), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    Instr_2_click = event.Mouse(win=win)
    x, y = [None, None]
    Instr_2_click.mouseClock = core.Clock()
    
    # --- Initialize components for Routine "Instr_3" ---
    text_3 = visual.TextStim(win=win, name='text_3',
        text='More syllables will sound like the following:',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "Instr_4" ---
    sound_pract_trunc = sound.Sound(
        'A', 
        secs=-1, 
        stereo=True, 
        hamming=True, 
        speaker='sound_pract_trunc',    name='sound_pract_trunc'
    )
    sound_pract_trunc.setVolume(1.0)
    text_4 = visual.TextStim(win=win, name='text_4',
        text='More syllables will sound like the following:',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    
    # --- Initialize components for Routine "Instr_5" ---
    Instr_5_text = visual.TextStim(win=win, name='Instr_5_text',
        text='Your job in this task is to press the ‘space bar’ every time you hear the syllable that you will hear played at the beginning of the trial.\n\nPlease try to press the space bar as quickly and as accurately as possible. \n\nYou will also see the target syllable displayed at the bottom of the screen throughout the entire trial.',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    Instr_5_text_2 = visual.TextStim(win=win, name='Instr_5_text_2',
        text='Please click HERE to see an example',
        font='Open Sans',
        pos=(0, -0.4), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    click_Instr_5 = event.Mouse(win=win)
    x, y = [None, None]
    click_Instr_5.mouseClock = core.Clock()
    
    # --- Initialize components for Routine "go_routine" ---
    # Run 'Begin Experiment' code from code_5
    trialNumber = 0;
    go_target=0;
    
    # --- Initialize components for Routine "Target_info" ---
    text_2 = visual.TextStim(win=win, name='text_2',
        text='',
        font='Open Sans',
        pos=(0, 0.25), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    target_wind = visual.TextStim(win=win, name='target_wind',
        text='',
        font='Open Sans',
        pos=(0, -0.3), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    sound_target_info = sound.Sound(
        'A', 
        secs=-1, 
        stereo=True, 
        hamming=True, 
        speaker='sound_target_info',    name='sound_target_info'
    )
    sound_target_info.setVolume(1.0)
    
    # --- Initialize components for Routine "Instr_6" ---
    sound_pract_trunc_2 = sound.Sound(
        'A', 
        secs=-1, 
        stereo=True, 
        hamming=True, 
        speaker='sound_pract_trunc_2',    name='sound_pract_trunc_2'
    )
    sound_pract_trunc_2.setVolume(1.0)
    text_7 = visual.TextStim(win=win, name='text_7',
        text='',
        font='Arial',
        pos=(0, -0.3), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    
    # --- Initialize components for Routine "Instr_7" ---
    
    # --- Initialize components for Routine "feedb_Instr" ---
    pos_image = visual.ImageStim(
        win=win,
        name='pos_image', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.3, -0.1), draggable=False, size=(0.2, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=0.0)
    neg_image = visual.ImageStim(
        win=win,
        name='neg_image', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0.3, -0.1), draggable=False, size=(0.2, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-1.0)
    Feedb_instr = visual.TextStim(win=win, name='Feedb_instr',
        text='You will also receive feedback. If you quickly and accurately detect the target syllable, you will see a thumb up. Otherwise, you will see a thumb down. ',
        font='Arial',
        pos=(0, 0.2), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    Instr_feedb = visual.TextStim(win=win, name='Instr_feedb',
        text='Please click HERE to continue',
        font='Arial',
        pos=(0, -.30), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-3.0);
    instr_feedb_click = event.Mouse(win=win)
    x, y = [None, None]
    instr_feedb_click.mouseClock = core.Clock()
    
    # --- Initialize components for Routine "Instr_8" ---
    text_8Instr_8_text_1 = visual.TextStim(win=win, name='text_8Instr_8_text_1',
        text='Ok, now we will go through a practice trial.',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    Instr_8_text_2 = visual.TextStim(win=win, name='Instr_8_text_2',
        text='Please click HERE to start',
        font='Open Sans',
        pos=(0, -0.4), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    click_instr_8 = event.Mouse(win=win)
    x, y = [None, None]
    click_instr_8.mouseClock = core.Clock()
    
    # --- Initialize components for Routine "go_routine" ---
    # Run 'Begin Experiment' code from code_5
    trialNumber = 0;
    go_target=0;
    
    # --- Initialize components for Routine "Target_info" ---
    text_2 = visual.TextStim(win=win, name='text_2',
        text='',
        font='Open Sans',
        pos=(0, 0.25), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    target_wind = visual.TextStim(win=win, name='target_wind',
        text='',
        font='Open Sans',
        pos=(0, -0.3), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    sound_target_info = sound.Sound(
        'A', 
        secs=-1, 
        stereo=True, 
        hamming=True, 
        speaker='sound_target_info',    name='sound_target_info'
    )
    sound_target_info.setVolume(1.0)
    
    # --- Initialize components for Routine "Trial" ---
    Syllable = sound.Sound(
        'A', 
        secs=-1, 
        stereo=True, 
        hamming=True, 
        speaker='Syllable',    name='Syllable'
    )
    Syllable.setVolume(1.0)
    key_resp = keyboard.Keyboard(deviceName='key_resp')
    target_syll = visual.TextStim(win=win, name='target_syll',
        text='',
        font='Arial',
        pos=(0, -0.30), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    # Run 'Begin Experiment' code from code_6
    # initialize a variable checking if the target has appeared 
    target_appeared = 0;
    accuracy = [0];
    is_recording=False; # variable which controls the recording of the key presses
    TargetClock = core.Clock()
    
    # timer for the image
    ImageTimerClock = core.Clock()
    time_image = None
    show_image=False
    
    # set up a variable which stores the position in word of the target
    target_pos = None
    # and a variable which stores the word repetition of the target
    target_rep = None
    
    # variable for storing the corr respooses
    resp_corr = [0,0]
    
    feedb_image = visual.ImageStim(
        win=win,
        name='feedb_image', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0, 0), draggable=False, size=(0.2, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-4.0)
    
    # --- Initialize components for Routine "break_loop" ---
    # Run 'Begin Experiment' code from break_loop_2
    msg = []
    
    # --- Initialize components for Routine "repeat_practice" ---
    practice_message = visual.TextStim(win=win, name='practice_message',
        text='',
        font='Open Sans',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    repeat_pract_mouse = event.Mouse(win=win)
    x, y = [None, None]
    repeat_pract_mouse.mouseClock = core.Clock()
    repeat_practice_resp = keyboard.Keyboard(deviceName='repeat_practice_resp')
    practice_message_2 = visual.TextStim(win=win, name='practice_message_2',
        text='',
        font='Open Sans',
        pos=(0, -0.4), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-4.0);
    
    # --- Initialize components for Routine "SAM_instr_loop" ---
    SAM_slides = visual.ImageStim(
        win=win,
        name='SAM_slides', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0, 0), draggable=False, size=(1.8, 1),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=0.0)
    SAM_instr_loop_mouse = event.Mouse(win=win)
    x, y = [None, None]
    SAM_instr_loop_mouse.mouseClock = core.Clock()
    
    # --- Initialize components for Routine "SAM_1" ---
    text_1_SAM_2 = visual.TextStim(win=win, name='text_1_SAM_2',
        text='How do you feel right now?',
        font='Open Sans',
        pos=(0, 0.425), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    ValenceImg_2 = visual.ImageStim(
        win=win,
        name='ValenceImg_2', 
        image='sam image.png', mask=None, anchor='center',
        ori=0, pos=(0, 0.225), draggable=False, size=(1.05,0.19),
        color=[1,1,1], colorSpace='rgb', opacity=1,
        flipHoriz=False, flipVert=False,
        texRes=128, interpolate=True, depth=-1.0)
    text_valence_2 = visual.TextStim(win=win, name='text_valence_2',
        text='Positive                                                                        Negative',
        font='Arial',
        pos=(0.015, 0.075), draggable=False, height=0.06, wrapWidth=2.5, ori=0, 
        color='white', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-2.0);
    slider_valence = visual.Slider(win=win, name='slider_valence',
        startValue=None, size=(0.81, 0.05), pos=(0, 0.075), units=win.units,
        labels=None, ticks=(1, 25, 50, 75, 100), granularity=0.0,
        style='rating', styleTweaks=(), opacity=None,
        labelColor='LightGray', markerColor=[-1.0000, -1.0000, 1.0000], lineColor='White', colorSpace='rgb',
        font='Open Sans', labelHeight=0.05,
        flip=False, ori=0.0, depth=-3, readOnly=False)
    text_arousal = visual.TextStim(win=win, name='text_arousal',
        text='Excited                                                                       Calm',
        font='Arial',
        pos=(0.015, -0.30), draggable=False, height=0.06, wrapWidth=2.5, ori=0, 
        color='white', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-4.0);
    slider_arousal_1 = visual.Slider(win=win, name='slider_arousal_1',
        startValue=None, size=(0.81, 0.05), pos=(0, -0.30), units=win.units,
        labels=None, ticks=(1, 25, 50, 75, 100), granularity=0.0,
        style='rating', styleTweaks=(), opacity=None,
        labelColor='LightGray', markerColor=[0.0824, -0.6627, 0.7725], lineColor='White', colorSpace='rgb',
        font='Open Sans', labelHeight=0.05,
        flip=False, ori=0.0, depth=-5, readOnly=False)
    SAM1_mouse_2 = event.Mouse(win=win)
    x, y = [None, None]
    SAM1_mouse_2.mouseClock = core.Clock()
    text_continue_2 = visual.TextStim(win=win, name='text_continue_2',
        text='Click HERE to continue',
        font='Arial',
        pos=(0, -0.425), draggable=False, height=0.06, wrapWidth=2, ori=0, 
        color='white', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-7.0);
    arousal_image = visual.ImageStim(
        win=win,
        name='arousal_image', 
        image='sam arousal.png', mask=None, anchor='center',
        ori=0.0, pos=(0, -0.15), draggable=False, size=(1.05,0.19),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-8.0)
    # Run 'Begin Experiment' code from code_9
    # initialize response flags
    responded_slider_valence = False
    responded_mouse_valence = False#
    
    responded_slider_arousal = False
    responded_mouse_arousal= False#
    
    # --- Initialize components for Routine "repeat_instruction" ---
    rep_instr_text = visual.TextStim(win=win, name='rep_instr_text',
        text='Please repeat the instructions with your own words to the experimenter\nand click HERE when you are ready to start with some the task',
        font='Open Sans',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    repeat_instr_mouse = event.Mouse(win=win)
    x, y = [None, None]
    repeat_instr_mouse.mouseClock = core.Clock()
    
    # --- Initialize components for Routine "pre_start" ---
    pre_start_text = visual.TextStim(win=win, name='pre_start_text',
        text='The task will start now...',
        font='Open Sans',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "go_routine" ---
    # Run 'Begin Experiment' code from code_5
    trialNumber = 0;
    go_target=0;
    
    # --- Initialize components for Routine "Target_info" ---
    text_2 = visual.TextStim(win=win, name='text_2',
        text='',
        font='Open Sans',
        pos=(0, 0.25), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    target_wind = visual.TextStim(win=win, name='target_wind',
        text='',
        font='Open Sans',
        pos=(0, -0.3), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    sound_target_info = sound.Sound(
        'A', 
        secs=-1, 
        stereo=True, 
        hamming=True, 
        speaker='sound_target_info',    name='sound_target_info'
    )
    sound_target_info.setVolume(1.0)
    
    # --- Initialize components for Routine "Trial" ---
    Syllable = sound.Sound(
        'A', 
        secs=-1, 
        stereo=True, 
        hamming=True, 
        speaker='Syllable',    name='Syllable'
    )
    Syllable.setVolume(1.0)
    key_resp = keyboard.Keyboard(deviceName='key_resp')
    target_syll = visual.TextStim(win=win, name='target_syll',
        text='',
        font='Arial',
        pos=(0, -0.30), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    # Run 'Begin Experiment' code from code_6
    # initialize a variable checking if the target has appeared 
    target_appeared = 0;
    accuracy = [0];
    is_recording=False; # variable which controls the recording of the key presses
    TargetClock = core.Clock()
    
    # timer for the image
    ImageTimerClock = core.Clock()
    time_image = None
    show_image=False
    
    # set up a variable which stores the position in word of the target
    target_pos = None
    # and a variable which stores the word repetition of the target
    target_rep = None
    
    # variable for storing the corr respooses
    resp_corr = [0,0]
    
    feedb_image = visual.ImageStim(
        win=win,
        name='feedb_image', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0, 0), draggable=False, size=(0.2, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-4.0)
    
    # --- Initialize components for Routine "SAM" ---
    text_1_SAM_practice = visual.TextStim(win=win, name='text_1_SAM_practice',
        text='How do you feel right now?',
        font='Open Sans',
        pos=(0, 0.425), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    ValenceImg_practice = visual.ImageStim(
        win=win,
        name='ValenceImg_practice', 
        image='sam image.png', mask=None, anchor='center',
        ori=0, pos=(0, 0.225), draggable=False, size=(1.05,0.19),
        color=[1,1,1], colorSpace='rgb', opacity=1,
        flipHoriz=False, flipVert=False,
        texRes=128, interpolate=True, depth=-1.0)
    text_valence_practice = visual.TextStim(win=win, name='text_valence_practice',
        text='Positive                                                                        Negative',
        font='Arial',
        pos=(0.015, 0.075), draggable=False, height=0.06, wrapWidth=2.5, ori=0, 
        color='white', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-2.0);
    slider_valence_2 = visual.Slider(win=win, name='slider_valence_2',
        startValue=None, size=(0.81, 0.05), pos=(0, 0.075), units=win.units,
        labels=None, ticks=(1, 25, 50, 75, 100), granularity=0.0,
        style='rating', styleTweaks=(), opacity=None,
        labelColor='LightGray', markerColor=[-1.0000, -1.0000, 1.0000], lineColor='White', colorSpace='rgb',
        font='Open Sans', labelHeight=0.05,
        flip=False, ori=0.0, depth=-3, readOnly=False)
    text_arousal_practice = visual.TextStim(win=win, name='text_arousal_practice',
        text='Excited                                                                       Calm',
        font='Arial',
        pos=(0.015, -0.30), draggable=False, height=0.06, wrapWidth=2.5, ori=0, 
        color='white', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-4.0);
    slider_arousal = visual.Slider(win=win, name='slider_arousal',
        startValue=None, size=(0.81, 0.05), pos=(0, -0.30), units=win.units,
        labels=None, ticks=(1, 25, 50, 75, 100), granularity=0.0,
        style='rating', styleTweaks=(), opacity=None,
        labelColor='LightGray', markerColor=[0.0824, -0.6627, 0.7725], lineColor='White', colorSpace='rgb',
        font='Open Sans', labelHeight=0.05,
        flip=False, ori=0.0, depth=-5, readOnly=False)
    SAM_mouse = event.Mouse(win=win)
    x, y = [None, None]
    SAM_mouse.mouseClock = core.Clock()
    text_continue_practice = visual.TextStim(win=win, name='text_continue_practice',
        text='Click HERE to continue',
        font='Arial',
        pos=(0, -0.425), draggable=False, height=0.06, wrapWidth=2, ori=0, 
        color='white', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-7.0);
    arousal_image_practice = visual.ImageStim(
        win=win,
        name='arousal_image_practice', 
        image='sam arousal.png', mask=None, anchor='center',
        ori=0.0, pos=(0, -0.15), draggable=False, size=(1.05,0.19),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-8.0)
    # Run 'Begin Experiment' code from code_10
    # initialize response flags
    responded_slider_valence = False
    responded_mouse_valence = False#
    
    responded_slider_arousal = False
    responded_mouse_arousal= False#
    
    # --- Initialize components for Routine "Cont_or_break" ---
    Instr_cont_break = visual.TextStim(win=win, name='Instr_cont_break',
        text='You will now continue with another stream of syllables. \n\nPlease take a break if you have to and click HERE when you are ready to start',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    Instr_cont_break_click = event.Mouse(win=win)
    x, y = [None, None]
    Instr_cont_break_click.mouseClock = core.Clock()
    
    # --- Initialize components for Routine "Motivation_quest" ---
    Mot_q = visual.TextStim(win=win, name='Mot_q',
        text='Thanks for doing the task!\n\nCould you indicate how motivated were you at doing the task, \n\n1 = No Motivated at all and      \n5 = Very Motivated',
        font='Arial',
        pos=(0, 0.3), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    slider = visual.Slider(win=win, name='slider',
        startValue=None, size=(1.0, 0.1), pos=(0, 0), units=win.units,
        labels=(1,2,3,4,5), ticks=(1, 2, 3, 4, 5), granularity=0.0,
        style='rating', styleTweaks=(), opacity=None,
        labelColor='LightGray', markerColor='Red', lineColor='White', colorSpace='rgb',
        font='Open Sans', labelHeight=0.05,
        flip=False, ori=0.0, depth=-1, readOnly=False)
    PleaseclickHERE = visual.TextStim(win=win, name='PleaseclickHERE',
        text='Please click HERE to continue',
        font='Arial',
        pos=(0, -0.4), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    mouse_3 = event.Mouse(win=win)
    x, y = [None, None]
    mouse_3.mouseClock = core.Clock()
    
    # --- Initialize components for Routine "thanks_3" ---
    thank_you = visual.TextStim(win=win, name='thank_you',
        text='Thank you for completing the task!\n\nPlease refer to the experimenter.\n\nPlease press HERE to continue',
        font='Open Sans',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    mouse_thanks = event.Mouse(win=win)
    x, y = [None, None]
    mouse_thanks.mouseClock = core.Clock()
    
    # --- Initialize components for Routine "end_routine" ---
    end_message = visual.TextStim(win=win, name='end_message',
        text='Thanks for participating in this study!\n\nAfter the experiment ends, please do not close the window immediately, but wait for the message that it is okay to close it. \n\nPlease press HERE to end the experiment',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    end_message_click = event.Mouse(win=win)
    x, y = [None, None]
    end_message_click.mouseClock = core.Clock()
    
    # create some handy timers
    
    # global clock to track the time since experiment started
    if globalClock is None:
        # create a clock if not given one
        globalClock = core.Clock()
    if isinstance(globalClock, str):
        # if given a string, make a clock accoridng to it
        if globalClock == 'float':
            # get timestamps as a simple value
            globalClock = core.Clock(format='float')
        elif globalClock == 'iso':
            # get timestamps in ISO format
            globalClock = core.Clock(format='%Y-%m-%d_%H:%M:%S.%f%z')
        else:
            # get timestamps in a custom format
            globalClock = core.Clock(format=globalClock)
    if ioServer is not None:
        ioServer.syncClock(globalClock)
    logging.setDefaultClock(globalClock)
    # routine timer to track time remaining of each (possibly non-slip) routine
    routineTimer = core.Clock()
    win.flip()  # flip window to reset last flip timer
    # store the exact time the global clock started
    expInfo['expStart'] = data.getDateStr(
        format='%Y-%m-%d %Hh%M.%S.%f %z', fractionalSecondDigits=6
    )
    
    # --- Prepare to start Routine "Intro" ---
    # create an object to store info about Routine Intro
    Intro = data.Routine(
        name='Intro',
        components=[],
    )
    Intro.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # store start times for Intro
    Intro.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    Intro.tStart = globalClock.getTime(format='float')
    Intro.status = STARTED
    thisExp.addData('Intro.started', Intro.tStart)
    Intro.maxDuration = None
    # keep track of which components have finished
    IntroComponents = Intro.components
    for thisComponent in Intro.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "Intro" ---
    Intro.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=Intro,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            Intro.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in Intro.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "Intro" ---
    for thisComponent in Intro.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for Intro
    Intro.tStop = globalClock.getTime(format='float')
    Intro.tStopRefresh = tThisFlipGlobal
    thisExp.addData('Intro.stopped', Intro.tStop)
    thisExp.nextEntry()
    # the Routine "Intro" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "Welcome_message" ---
    # create an object to store info about Routine Welcome_message
    Welcome_message = data.Routine(
        name='Welcome_message',
        components=[image, text_5, mouse],
    )
    Welcome_message.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # setup some python lists for storing info about the mouse
    mouse.x = []
    mouse.y = []
    mouse.leftButton = []
    mouse.midButton = []
    mouse.rightButton = []
    mouse.time = []
    gotValidClick = False  # until a click is received
    # store start times for Welcome_message
    Welcome_message.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    Welcome_message.tStart = globalClock.getTime(format='float')
    Welcome_message.status = STARTED
    thisExp.addData('Welcome_message.started', Welcome_message.tStart)
    Welcome_message.maxDuration = None
    # keep track of which components have finished
    Welcome_messageComponents = Welcome_message.components
    for thisComponent in Welcome_message.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "Welcome_message" ---
    Welcome_message.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *image* updates
        
        # if image is starting this frame...
        if image.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            image.frameNStart = frameN  # exact frame index
            image.tStart = t  # local t and not account for scr refresh
            image.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(image, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'image.started')
            # update status
            image.status = STARTED
            image.setAutoDraw(True)
        
        # if image is active this frame...
        if image.status == STARTED:
            # update params
            pass
        
        # *text_5* updates
        
        # if text_5 is starting this frame...
        if text_5.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_5.frameNStart = frameN  # exact frame index
            text_5.tStart = t  # local t and not account for scr refresh
            text_5.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_5, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_5.started')
            # update status
            text_5.status = STARTED
            text_5.setAutoDraw(True)
        
        # if text_5 is active this frame...
        if text_5.status == STARTED:
            # update params
            pass
        # *mouse* updates
        
        # if mouse is starting this frame...
        if mouse.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            mouse.frameNStart = frameN  # exact frame index
            mouse.tStart = t  # local t and not account for scr refresh
            mouse.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(mouse, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.addData('mouse.started', t)
            # update status
            mouse.status = STARTED
            mouse.mouseClock.reset()
            prevButtonState = mouse.getPressed()  # if button is down already this ISN'T a new click
        if mouse.status == STARTED:  # only update if started and not finished!
            buttons = mouse.getPressed()
            if buttons != prevButtonState:  # button state changed?
                prevButtonState = buttons
                if sum(buttons) > 0:  # state changed to a new click
                    pass
                    x, y = mouse.getPos()
                    mouse.x.append(x)
                    mouse.y.append(y)
                    buttons = mouse.getPressed()
                    mouse.leftButton.append(buttons[0])
                    mouse.midButton.append(buttons[1])
                    mouse.rightButton.append(buttons[2])
                    mouse.time.append(mouse.mouseClock.getTime())
                    
                    continueRoutine = False  # end routine on response
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=Welcome_message,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            Welcome_message.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in Welcome_message.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "Welcome_message" ---
    for thisComponent in Welcome_message.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for Welcome_message
    Welcome_message.tStop = globalClock.getTime(format='float')
    Welcome_message.tStopRefresh = tThisFlipGlobal
    thisExp.addData('Welcome_message.stopped', Welcome_message.tStop)
    # store data for thisExp (ExperimentHandler)
    thisExp.addData('mouse.x', mouse.x)
    thisExp.addData('mouse.y', mouse.y)
    thisExp.addData('mouse.leftButton', mouse.leftButton)
    thisExp.addData('mouse.midButton', mouse.midButton)
    thisExp.addData('mouse.rightButton', mouse.rightButton)
    thisExp.addData('mouse.time', mouse.time)
    thisExp.nextEntry()
    # the Routine "Welcome_message" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "Instr_1" ---
    # create an object to store info about Routine Instr_1
    Instr_1 = data.Routine(
        name='Instr_1',
        components=[Instr_text_1, key_resp_inst, Instr_text_2, Instr_1_click],
    )
    Instr_1.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # create starting attributes for key_resp_inst
    key_resp_inst.keys = []
    key_resp_inst.rt = []
    _key_resp_inst_allKeys = []
    # setup some python lists for storing info about the Instr_1_click
    Instr_1_click.x = []
    Instr_1_click.y = []
    Instr_1_click.leftButton = []
    Instr_1_click.midButton = []
    Instr_1_click.rightButton = []
    Instr_1_click.time = []
    Instr_1_click.clicked_name = []
    gotValidClick = False  # until a click is received
    # store start times for Instr_1
    Instr_1.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    Instr_1.tStart = globalClock.getTime(format='float')
    Instr_1.status = STARTED
    thisExp.addData('Instr_1.started', Instr_1.tStart)
    Instr_1.maxDuration = None
    # keep track of which components have finished
    Instr_1Components = Instr_1.components
    for thisComponent in Instr_1.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "Instr_1" ---
    Instr_1.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *Instr_text_1* updates
        
        # if Instr_text_1 is starting this frame...
        if Instr_text_1.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            Instr_text_1.frameNStart = frameN  # exact frame index
            Instr_text_1.tStart = t  # local t and not account for scr refresh
            Instr_text_1.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(Instr_text_1, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'Instr_text_1.started')
            # update status
            Instr_text_1.status = STARTED
            Instr_text_1.setAutoDraw(True)
        
        # if Instr_text_1 is active this frame...
        if Instr_text_1.status == STARTED:
            # update params
            pass
        
        # *key_resp_inst* updates
        waitOnFlip = False
        
        # if key_resp_inst is starting this frame...
        if key_resp_inst.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            key_resp_inst.frameNStart = frameN  # exact frame index
            key_resp_inst.tStart = t  # local t and not account for scr refresh
            key_resp_inst.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(key_resp_inst, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'key_resp_inst.started')
            # update status
            key_resp_inst.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(key_resp_inst.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(key_resp_inst.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if key_resp_inst.status == STARTED and not waitOnFlip:
            theseKeys = key_resp_inst.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _key_resp_inst_allKeys.extend(theseKeys)
            if len(_key_resp_inst_allKeys):
                key_resp_inst.keys = _key_resp_inst_allKeys[-1].name  # just the last key pressed
                key_resp_inst.rt = _key_resp_inst_allKeys[-1].rt
                key_resp_inst.duration = _key_resp_inst_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # *Instr_text_2* updates
        
        # if Instr_text_2 is starting this frame...
        if Instr_text_2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            Instr_text_2.frameNStart = frameN  # exact frame index
            Instr_text_2.tStart = t  # local t and not account for scr refresh
            Instr_text_2.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(Instr_text_2, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'Instr_text_2.started')
            # update status
            Instr_text_2.status = STARTED
            Instr_text_2.setAutoDraw(True)
        
        # if Instr_text_2 is active this frame...
        if Instr_text_2.status == STARTED:
            # update params
            pass
        # *Instr_1_click* updates
        
        # if Instr_1_click is starting this frame...
        if Instr_1_click.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            Instr_1_click.frameNStart = frameN  # exact frame index
            Instr_1_click.tStart = t  # local t and not account for scr refresh
            Instr_1_click.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(Instr_1_click, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.addData('Instr_1_click.started', t)
            # update status
            Instr_1_click.status = STARTED
            Instr_1_click.mouseClock.reset()
            prevButtonState = Instr_1_click.getPressed()  # if button is down already this ISN'T a new click
        if Instr_1_click.status == STARTED:  # only update if started and not finished!
            buttons = Instr_1_click.getPressed()
            if buttons != prevButtonState:  # button state changed?
                prevButtonState = buttons
                if sum(buttons) > 0:  # state changed to a new click
                    # check if the mouse was inside our 'clickable' objects
                    gotValidClick = False
                    clickableList = environmenttools.getFromNames(Instr_text_2, namespace=locals())
                    for obj in clickableList:
                        # is this object clicked on?
                        if obj.contains(Instr_1_click):
                            gotValidClick = True
                            Instr_1_click.clicked_name.append(obj.name)
                    if not gotValidClick:
                        Instr_1_click.clicked_name.append(None)
                    x, y = Instr_1_click.getPos()
                    Instr_1_click.x.append(x)
                    Instr_1_click.y.append(y)
                    buttons = Instr_1_click.getPressed()
                    Instr_1_click.leftButton.append(buttons[0])
                    Instr_1_click.midButton.append(buttons[1])
                    Instr_1_click.rightButton.append(buttons[2])
                    Instr_1_click.time.append(Instr_1_click.mouseClock.getTime())
                    if gotValidClick:
                        continueRoutine = False  # end routine on response
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=Instr_1,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            Instr_1.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in Instr_1.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "Instr_1" ---
    for thisComponent in Instr_1.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for Instr_1
    Instr_1.tStop = globalClock.getTime(format='float')
    Instr_1.tStopRefresh = tThisFlipGlobal
    thisExp.addData('Instr_1.stopped', Instr_1.tStop)
    # check responses
    if key_resp_inst.keys in ['', [], None]:  # No response was made
        key_resp_inst.keys = None
    thisExp.addData('key_resp_inst.keys',key_resp_inst.keys)
    if key_resp_inst.keys != None:  # we had a response
        thisExp.addData('key_resp_inst.rt', key_resp_inst.rt)
        thisExp.addData('key_resp_inst.duration', key_resp_inst.duration)
    # store data for thisExp (ExperimentHandler)
    thisExp.addData('Instr_1_click.x', Instr_1_click.x)
    thisExp.addData('Instr_1_click.y', Instr_1_click.y)
    thisExp.addData('Instr_1_click.leftButton', Instr_1_click.leftButton)
    thisExp.addData('Instr_1_click.midButton', Instr_1_click.midButton)
    thisExp.addData('Instr_1_click.rightButton', Instr_1_click.rightButton)
    thisExp.addData('Instr_1_click.time', Instr_1_click.time)
    thisExp.addData('Instr_1_click.clicked_name', Instr_1_click.clicked_name)
    thisExp.nextEntry()
    # the Routine "Instr_1" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "Instr_2" ---
    # create an object to store info about Routine Instr_2
    Instr_2 = data.Routine(
        name='Instr_2',
        components=[Instr_2_text_1, sample_sound, Instr_2_text_2, Instr_2_click],
    )
    Instr_2.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    sample_sound.setSound('sel_sounds/male/be.mp3', hamming=True)
    sample_sound.setVolume(1.0, log=False)
    sample_sound.seek(0)
    # setup some python lists for storing info about the Instr_2_click
    Instr_2_click.x = []
    Instr_2_click.y = []
    Instr_2_click.leftButton = []
    Instr_2_click.midButton = []
    Instr_2_click.rightButton = []
    Instr_2_click.time = []
    Instr_2_click.clicked_name = []
    gotValidClick = False  # until a click is received
    # store start times for Instr_2
    Instr_2.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    Instr_2.tStart = globalClock.getTime(format='float')
    Instr_2.status = STARTED
    thisExp.addData('Instr_2.started', Instr_2.tStart)
    Instr_2.maxDuration = None
    # keep track of which components have finished
    Instr_2Components = Instr_2.components
    for thisComponent in Instr_2.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "Instr_2" ---
    Instr_2.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *Instr_2_text_1* updates
        
        # if Instr_2_text_1 is starting this frame...
        if Instr_2_text_1.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            Instr_2_text_1.frameNStart = frameN  # exact frame index
            Instr_2_text_1.tStart = t  # local t and not account for scr refresh
            Instr_2_text_1.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(Instr_2_text_1, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'Instr_2_text_1.started')
            # update status
            Instr_2_text_1.status = STARTED
            Instr_2_text_1.setAutoDraw(True)
        
        # if Instr_2_text_1 is active this frame...
        if Instr_2_text_1.status == STARTED:
            # update params
            pass
        
        # *sample_sound* updates
        
        # if sample_sound is starting this frame...
        if sample_sound.status == NOT_STARTED and tThisFlip >= 1-frameTolerance:
            # keep track of start time/frame for later
            sample_sound.frameNStart = frameN  # exact frame index
            sample_sound.tStart = t  # local t and not account for scr refresh
            sample_sound.tStartRefresh = tThisFlipGlobal  # on global time
            # add timestamp to datafile
            thisExp.addData('sample_sound.started', tThisFlipGlobal)
            # update status
            sample_sound.status = STARTED
            sample_sound.play(when=win)  # sync with win flip
        
        # if sample_sound is stopping this frame...
        if sample_sound.status == STARTED:
            if bool(False) or sample_sound.isFinished:
                # keep track of stop time/frame for later
                sample_sound.tStop = t  # not accounting for scr refresh
                sample_sound.tStopRefresh = tThisFlipGlobal  # on global time
                sample_sound.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'sample_sound.stopped')
                # update status
                sample_sound.status = FINISHED
                sample_sound.stop()
        
        # *Instr_2_text_2* updates
        
        # if Instr_2_text_2 is starting this frame...
        if Instr_2_text_2.status == NOT_STARTED and tThisFlip >= 2-frameTolerance:
            # keep track of start time/frame for later
            Instr_2_text_2.frameNStart = frameN  # exact frame index
            Instr_2_text_2.tStart = t  # local t and not account for scr refresh
            Instr_2_text_2.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(Instr_2_text_2, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'Instr_2_text_2.started')
            # update status
            Instr_2_text_2.status = STARTED
            Instr_2_text_2.setAutoDraw(True)
        
        # if Instr_2_text_2 is active this frame...
        if Instr_2_text_2.status == STARTED:
            # update params
            pass
        # *Instr_2_click* updates
        
        # if Instr_2_click is starting this frame...
        if Instr_2_click.status == NOT_STARTED and t >= 2-frameTolerance:
            # keep track of start time/frame for later
            Instr_2_click.frameNStart = frameN  # exact frame index
            Instr_2_click.tStart = t  # local t and not account for scr refresh
            Instr_2_click.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(Instr_2_click, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.addData('Instr_2_click.started', t)
            # update status
            Instr_2_click.status = STARTED
            Instr_2_click.mouseClock.reset()
            prevButtonState = Instr_2_click.getPressed()  # if button is down already this ISN'T a new click
        if Instr_2_click.status == STARTED:  # only update if started and not finished!
            buttons = Instr_2_click.getPressed()
            if buttons != prevButtonState:  # button state changed?
                prevButtonState = buttons
                if sum(buttons) > 0:  # state changed to a new click
                    # check if the mouse was inside our 'clickable' objects
                    gotValidClick = False
                    clickableList = environmenttools.getFromNames(Instr_2_text_2, namespace=locals())
                    for obj in clickableList:
                        # is this object clicked on?
                        if obj.contains(Instr_2_click):
                            gotValidClick = True
                            Instr_2_click.clicked_name.append(obj.name)
                    if not gotValidClick:
                        Instr_2_click.clicked_name.append(None)
                    x, y = Instr_2_click.getPos()
                    Instr_2_click.x.append(x)
                    Instr_2_click.y.append(y)
                    buttons = Instr_2_click.getPressed()
                    Instr_2_click.leftButton.append(buttons[0])
                    Instr_2_click.midButton.append(buttons[1])
                    Instr_2_click.rightButton.append(buttons[2])
                    Instr_2_click.time.append(Instr_2_click.mouseClock.getTime())
                    if gotValidClick:
                        continueRoutine = False  # end routine on response
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=Instr_2,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            Instr_2.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in Instr_2.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "Instr_2" ---
    for thisComponent in Instr_2.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for Instr_2
    Instr_2.tStop = globalClock.getTime(format='float')
    Instr_2.tStopRefresh = tThisFlipGlobal
    thisExp.addData('Instr_2.stopped', Instr_2.tStop)
    sample_sound.pause()  # ensure sound has stopped at end of Routine
    # store data for thisExp (ExperimentHandler)
    thisExp.addData('Instr_2_click.x', Instr_2_click.x)
    thisExp.addData('Instr_2_click.y', Instr_2_click.y)
    thisExp.addData('Instr_2_click.leftButton', Instr_2_click.leftButton)
    thisExp.addData('Instr_2_click.midButton', Instr_2_click.midButton)
    thisExp.addData('Instr_2_click.rightButton', Instr_2_click.rightButton)
    thisExp.addData('Instr_2_click.time', Instr_2_click.time)
    thisExp.addData('Instr_2_click.clicked_name', Instr_2_click.clicked_name)
    thisExp.nextEntry()
    # the Routine "Instr_2" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "Instr_3" ---
    # create an object to store info about Routine Instr_3
    Instr_3 = data.Routine(
        name='Instr_3',
        components=[text_3],
    )
    Instr_3.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # store start times for Instr_3
    Instr_3.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    Instr_3.tStart = globalClock.getTime(format='float')
    Instr_3.status = STARTED
    thisExp.addData('Instr_3.started', Instr_3.tStart)
    Instr_3.maxDuration = None
    # keep track of which components have finished
    Instr_3Components = Instr_3.components
    for thisComponent in Instr_3.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "Instr_3" ---
    Instr_3.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine and routineTimer.getTime() < 2.0:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text_3* updates
        
        # if text_3 is starting this frame...
        if text_3.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_3.frameNStart = frameN  # exact frame index
            text_3.tStart = t  # local t and not account for scr refresh
            text_3.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_3, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_3.started')
            # update status
            text_3.status = STARTED
            text_3.setAutoDraw(True)
        
        # if text_3 is active this frame...
        if text_3.status == STARTED:
            # update params
            pass
        
        # if text_3 is stopping this frame...
        if text_3.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_3.tStartRefresh + 2-frameTolerance:
                # keep track of stop time/frame for later
                text_3.tStop = t  # not accounting for scr refresh
                text_3.tStopRefresh = tThisFlipGlobal  # on global time
                text_3.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_3.stopped')
                # update status
                text_3.status = FINISHED
                text_3.setAutoDraw(False)
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=Instr_3,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            Instr_3.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in Instr_3.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "Instr_3" ---
    for thisComponent in Instr_3.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for Instr_3
    Instr_3.tStop = globalClock.getTime(format='float')
    Instr_3.tStopRefresh = tThisFlipGlobal
    thisExp.addData('Instr_3.stopped', Instr_3.tStop)
    # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
    if Instr_3.maxDurationReached:
        routineTimer.addTime(-Instr_3.maxDuration)
    elif Instr_3.forceEnded:
        routineTimer.reset()
    else:
        routineTimer.addTime(-2.000000)
    thisExp.nextEntry()
    
    # set up handler to look after randomisation of conditions etc
    Instr_loop = data.TrialHandler2(
        name='Instr_loop',
        nReps=1.0, 
        method='sequential', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=data.importConditions(practice_stream_trunc), 
        seed=None, 
    )
    thisExp.addLoop(Instr_loop)  # add the loop to the experiment
    thisInstr_loop = Instr_loop.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisInstr_loop.rgb)
    if thisInstr_loop != None:
        for paramName in thisInstr_loop:
            globals()[paramName] = thisInstr_loop[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisInstr_loop in Instr_loop:
        Instr_loop.status = STARTED
        if hasattr(thisInstr_loop, 'status'):
            thisInstr_loop.status = STARTED
        currentLoop = Instr_loop
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisInstr_loop.rgb)
        if thisInstr_loop != None:
            for paramName in thisInstr_loop:
                globals()[paramName] = thisInstr_loop[paramName]
        
        # --- Prepare to start Routine "Instr_4" ---
        # create an object to store info about Routine Instr_4
        Instr_4 = data.Routine(
            name='Instr_4',
            components=[sound_pract_trunc, text_4],
        )
        Instr_4.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        sound_pract_trunc.setSound(syllable_path, hamming=True)
        sound_pract_trunc.setVolume(1.0, log=False)
        sound_pract_trunc.seek(0)
        # store start times for Instr_4
        Instr_4.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        Instr_4.tStart = globalClock.getTime(format='float')
        Instr_4.status = STARTED
        thisExp.addData('Instr_4.started', Instr_4.tStart)
        Instr_4.maxDuration = 0.35
        # keep track of which components have finished
        Instr_4Components = Instr_4.components
        for thisComponent in Instr_4.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "Instr_4" ---
        Instr_4.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisInstr_loop, 'status') and thisInstr_loop.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            # is it time to end the Routine? (based on local clock)
            if tThisFlip > Instr_4.maxDuration-frameTolerance:
                Instr_4.maxDurationReached = True
                continueRoutine = False
            
            # *sound_pract_trunc* updates
            
            # if sound_pract_trunc is starting this frame...
            if sound_pract_trunc.status == NOT_STARTED and tThisFlip >= 0.05-frameTolerance:
                # keep track of start time/frame for later
                sound_pract_trunc.frameNStart = frameN  # exact frame index
                sound_pract_trunc.tStart = t  # local t and not account for scr refresh
                sound_pract_trunc.tStartRefresh = tThisFlipGlobal  # on global time
                # add timestamp to datafile
                thisExp.addData('sound_pract_trunc.started', tThisFlipGlobal)
                # update status
                sound_pract_trunc.status = STARTED
                sound_pract_trunc.play(when=win)  # sync with win flip
            
            # if sound_pract_trunc is stopping this frame...
            if sound_pract_trunc.status == STARTED:
                if bool(False) or sound_pract_trunc.isFinished:
                    # keep track of stop time/frame for later
                    sound_pract_trunc.tStop = t  # not accounting for scr refresh
                    sound_pract_trunc.tStopRefresh = tThisFlipGlobal  # on global time
                    sound_pract_trunc.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'sound_pract_trunc.stopped')
                    # update status
                    sound_pract_trunc.status = FINISHED
                    sound_pract_trunc.stop()
            
            # *text_4* updates
            
            # if text_4 is starting this frame...
            if text_4.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_4.frameNStart = frameN  # exact frame index
                text_4.tStart = t  # local t and not account for scr refresh
                text_4.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_4, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_4.started')
                # update status
                text_4.status = STARTED
                text_4.setAutoDraw(True)
            
            # if text_4 is active this frame...
            if text_4.status == STARTED:
                # update params
                pass
            
            # if text_4 is stopping this frame...
            if text_4.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_4.tStartRefresh + 2-frameTolerance:
                    # keep track of stop time/frame for later
                    text_4.tStop = t  # not accounting for scr refresh
                    text_4.tStopRefresh = tThisFlipGlobal  # on global time
                    text_4.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'text_4.stopped')
                    # update status
                    text_4.status = FINISHED
                    text_4.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=Instr_4,
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                Instr_4.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in Instr_4.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "Instr_4" ---
        for thisComponent in Instr_4.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for Instr_4
        Instr_4.tStop = globalClock.getTime(format='float')
        Instr_4.tStopRefresh = tThisFlipGlobal
        thisExp.addData('Instr_4.stopped', Instr_4.tStop)
        sound_pract_trunc.pause()  # ensure sound has stopped at end of Routine
        # the Routine "Instr_4" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        # mark thisInstr_loop as finished
        if hasattr(thisInstr_loop, 'status'):
            thisInstr_loop.status = FINISHED
        # if awaiting a pause, pause now
        if Instr_loop.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            Instr_loop.status = STARTED
        thisExp.nextEntry()
        
    # completed 1.0 repeats of 'Instr_loop'
    Instr_loop.status = FINISHED
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    # --- Prepare to start Routine "Instr_5" ---
    # create an object to store info about Routine Instr_5
    Instr_5 = data.Routine(
        name='Instr_5',
        components=[Instr_5_text, Instr_5_text_2, click_Instr_5],
    )
    Instr_5.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # setup some python lists for storing info about the click_Instr_5
    click_Instr_5.x = []
    click_Instr_5.y = []
    click_Instr_5.leftButton = []
    click_Instr_5.midButton = []
    click_Instr_5.rightButton = []
    click_Instr_5.time = []
    click_Instr_5.clicked_name = []
    gotValidClick = False  # until a click is received
    # store start times for Instr_5
    Instr_5.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    Instr_5.tStart = globalClock.getTime(format='float')
    Instr_5.status = STARTED
    thisExp.addData('Instr_5.started', Instr_5.tStart)
    Instr_5.maxDuration = None
    # keep track of which components have finished
    Instr_5Components = Instr_5.components
    for thisComponent in Instr_5.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "Instr_5" ---
    Instr_5.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *Instr_5_text* updates
        
        # if Instr_5_text is starting this frame...
        if Instr_5_text.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            Instr_5_text.frameNStart = frameN  # exact frame index
            Instr_5_text.tStart = t  # local t and not account for scr refresh
            Instr_5_text.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(Instr_5_text, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'Instr_5_text.started')
            # update status
            Instr_5_text.status = STARTED
            Instr_5_text.setAutoDraw(True)
        
        # if Instr_5_text is active this frame...
        if Instr_5_text.status == STARTED:
            # update params
            pass
        
        # *Instr_5_text_2* updates
        
        # if Instr_5_text_2 is starting this frame...
        if Instr_5_text_2.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
            # keep track of start time/frame for later
            Instr_5_text_2.frameNStart = frameN  # exact frame index
            Instr_5_text_2.tStart = t  # local t and not account for scr refresh
            Instr_5_text_2.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(Instr_5_text_2, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'Instr_5_text_2.started')
            # update status
            Instr_5_text_2.status = STARTED
            Instr_5_text_2.setAutoDraw(True)
        
        # if Instr_5_text_2 is active this frame...
        if Instr_5_text_2.status == STARTED:
            # update params
            pass
        # *click_Instr_5* updates
        
        # if click_Instr_5 is starting this frame...
        if click_Instr_5.status == NOT_STARTED and t >= 0-frameTolerance:
            # keep track of start time/frame for later
            click_Instr_5.frameNStart = frameN  # exact frame index
            click_Instr_5.tStart = t  # local t and not account for scr refresh
            click_Instr_5.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(click_Instr_5, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.addData('click_Instr_5.started', t)
            # update status
            click_Instr_5.status = STARTED
            click_Instr_5.mouseClock.reset()
            prevButtonState = click_Instr_5.getPressed()  # if button is down already this ISN'T a new click
        if click_Instr_5.status == STARTED:  # only update if started and not finished!
            buttons = click_Instr_5.getPressed()
            if buttons != prevButtonState:  # button state changed?
                prevButtonState = buttons
                if sum(buttons) > 0:  # state changed to a new click
                    # check if the mouse was inside our 'clickable' objects
                    gotValidClick = False
                    clickableList = environmenttools.getFromNames(Instr_2_text_2, namespace=locals())
                    for obj in clickableList:
                        # is this object clicked on?
                        if obj.contains(click_Instr_5):
                            gotValidClick = True
                            click_Instr_5.clicked_name.append(obj.name)
                    if not gotValidClick:
                        click_Instr_5.clicked_name.append(None)
                    x, y = click_Instr_5.getPos()
                    click_Instr_5.x.append(x)
                    click_Instr_5.y.append(y)
                    buttons = click_Instr_5.getPressed()
                    click_Instr_5.leftButton.append(buttons[0])
                    click_Instr_5.midButton.append(buttons[1])
                    click_Instr_5.rightButton.append(buttons[2])
                    click_Instr_5.time.append(click_Instr_5.mouseClock.getTime())
                    if gotValidClick:
                        continueRoutine = False  # end routine on response
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=Instr_5,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            Instr_5.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in Instr_5.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "Instr_5" ---
    for thisComponent in Instr_5.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for Instr_5
    Instr_5.tStop = globalClock.getTime(format='float')
    Instr_5.tStopRefresh = tThisFlipGlobal
    thisExp.addData('Instr_5.stopped', Instr_5.tStop)
    # store data for thisExp (ExperimentHandler)
    thisExp.addData('click_Instr_5.x', click_Instr_5.x)
    thisExp.addData('click_Instr_5.y', click_Instr_5.y)
    thisExp.addData('click_Instr_5.leftButton', click_Instr_5.leftButton)
    thisExp.addData('click_Instr_5.midButton', click_Instr_5.midButton)
    thisExp.addData('click_Instr_5.rightButton', click_Instr_5.rightButton)
    thisExp.addData('click_Instr_5.time', click_Instr_5.time)
    thisExp.addData('click_Instr_5.clicked_name', click_Instr_5.clicked_name)
    thisExp.nextEntry()
    # the Routine "Instr_5" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # set up handler to look after randomisation of conditions etc
    Instr_loop_2 = data.TrialHandler2(
        name='Instr_loop_2',
        nReps=1.0, 
        method='sequential', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=data.importConditions(practice_stream_trunc), 
        seed=None, 
    )
    thisExp.addLoop(Instr_loop_2)  # add the loop to the experiment
    thisInstr_loop_2 = Instr_loop_2.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisInstr_loop_2.rgb)
    if thisInstr_loop_2 != None:
        for paramName in thisInstr_loop_2:
            globals()[paramName] = thisInstr_loop_2[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisInstr_loop_2 in Instr_loop_2:
        Instr_loop_2.status = STARTED
        if hasattr(thisInstr_loop_2, 'status'):
            thisInstr_loop_2.status = STARTED
        currentLoop = Instr_loop_2
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisInstr_loop_2.rgb)
        if thisInstr_loop_2 != None:
            for paramName in thisInstr_loop_2:
                globals()[paramName] = thisInstr_loop_2[paramName]
        
        # --- Prepare to start Routine "go_routine" ---
        # create an object to store info about Routine go_routine
        go_routine = data.Routine(
            name='go_routine',
            components=[],
        )
        go_routine.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from code_5
        
        
        
        # store start times for go_routine
        go_routine.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        go_routine.tStart = globalClock.getTime(format='float')
        go_routine.status = STARTED
        thisExp.addData('go_routine.started', go_routine.tStart)
        go_routine.maxDuration = None
        # keep track of which components have finished
        go_routineComponents = go_routine.components
        for thisComponent in go_routine.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "go_routine" ---
        go_routine.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisInstr_loop_2, 'status') and thisInstr_loop_2.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            # Run 'Each Frame' code from code_5
            if trialNumber == 0:
               go_target = 1
            else:
               go_target =0
                
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=go_routine,
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                go_routine.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in go_routine.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "go_routine" ---
        for thisComponent in go_routine.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for go_routine
        go_routine.tStop = globalClock.getTime(format='float')
        go_routine.tStopRefresh = tThisFlipGlobal
        thisExp.addData('go_routine.stopped', go_routine.tStop)
        # the Routine "go_routine" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # set up handler to look after randomisation of conditions etc
        trials_2 = data.TrialHandler2(
            name='trials_2',
            nReps=go_target, 
            method='sequential', 
            extraInfo=expInfo, 
            originPath=-1, 
            trialList=[None], 
            seed=None, 
        )
        thisExp.addLoop(trials_2)  # add the loop to the experiment
        thisTrial_2 = trials_2.trialList[0]  # so we can initialise stimuli with some values
        # abbreviate parameter names if possible (e.g. rgb = thisTrial_2.rgb)
        if thisTrial_2 != None:
            for paramName in thisTrial_2:
                globals()[paramName] = thisTrial_2[paramName]
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        
        for thisTrial_2 in trials_2:
            trials_2.status = STARTED
            if hasattr(thisTrial_2, 'status'):
                thisTrial_2.status = STARTED
            currentLoop = trials_2
            thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
            if thisSession is not None:
                # if running in a Session with a Liaison client, send data up to now
                thisSession.sendExperimentData()
            # abbreviate parameter names if possible (e.g. rgb = thisTrial_2.rgb)
            if thisTrial_2 != None:
                for paramName in thisTrial_2:
                    globals()[paramName] = thisTrial_2[paramName]
            
            # --- Prepare to start Routine "Target_info" ---
            # create an object to store info about Routine Target_info
            Target_info = data.Routine(
                name='Target_info',
                components=[text_2, target_wind, sound_target_info],
            )
            Target_info.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            # Run 'Begin Routine' code from code_3
            
            # clear the events
            event.clearEvents()
            
            #f thisN != 0:
            #    continueRoutine = False  # This will stop the routine from continuing
                
            c_target_path = target_syll_path +target+".mp3"
            
            # print(c_target_path)
            
            # print("target is" + target)
            text_2.setText('The target of this trial is\n\n\n')
            target_wind.setText(target)
            sound_target_info.setSound(c_target_path, secs=5, hamming=True)
            sound_target_info.setVolume(1.0, log=False)
            sound_target_info.seek(0)
            # store start times for Target_info
            Target_info.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            Target_info.tStart = globalClock.getTime(format='float')
            Target_info.status = STARTED
            thisExp.addData('Target_info.started', Target_info.tStart)
            Target_info.maxDuration = None
            # keep track of which components have finished
            Target_infoComponents = Target_info.components
            for thisComponent in Target_info.components:
                thisComponent.tStart = None
                thisComponent.tStop = None
                thisComponent.tStartRefresh = None
                thisComponent.tStopRefresh = None
                if hasattr(thisComponent, 'status'):
                    thisComponent.status = NOT_STARTED
            # reset timers
            t = 0
            _timeToFirstFrame = win.getFutureFlipTime(clock="now")
            frameN = -1
            
            # --- Run Routine "Target_info" ---
            Target_info.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine and routineTimer.getTime() < 6.0:
                # if trial has changed, end Routine now
                if hasattr(thisTrial_2, 'status') and thisTrial_2.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                
                # *text_2* updates
                
                # if text_2 is starting this frame...
                if text_2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    text_2.frameNStart = frameN  # exact frame index
                    text_2.tStart = t  # local t and not account for scr refresh
                    text_2.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(text_2, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'text_2.started')
                    # update status
                    text_2.status = STARTED
                    text_2.setAutoDraw(True)
                
                # if text_2 is active this frame...
                if text_2.status == STARTED:
                    # update params
                    pass
                
                # if text_2 is stopping this frame...
                if text_2.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > text_2.tStartRefresh + 6-frameTolerance:
                        # keep track of stop time/frame for later
                        text_2.tStop = t  # not accounting for scr refresh
                        text_2.tStopRefresh = tThisFlipGlobal  # on global time
                        text_2.frameNStop = frameN  # exact frame index
                        # add timestamp to datafile
                        thisExp.timestampOnFlip(win, 'text_2.stopped')
                        # update status
                        text_2.status = FINISHED
                        text_2.setAutoDraw(False)
                
                # *target_wind* updates
                
                # if target_wind is starting this frame...
                if target_wind.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    target_wind.frameNStart = frameN  # exact frame index
                    target_wind.tStart = t  # local t and not account for scr refresh
                    target_wind.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(target_wind, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'target_wind.started')
                    # update status
                    target_wind.status = STARTED
                    target_wind.setAutoDraw(True)
                
                # if target_wind is active this frame...
                if target_wind.status == STARTED:
                    # update params
                    pass
                
                # if target_wind is stopping this frame...
                if target_wind.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > target_wind.tStartRefresh + 6-frameTolerance:
                        # keep track of stop time/frame for later
                        target_wind.tStop = t  # not accounting for scr refresh
                        target_wind.tStopRefresh = tThisFlipGlobal  # on global time
                        target_wind.frameNStop = frameN  # exact frame index
                        # add timestamp to datafile
                        thisExp.timestampOnFlip(win, 'target_wind.stopped')
                        # update status
                        target_wind.status = FINISHED
                        target_wind.setAutoDraw(False)
                
                # *sound_target_info* updates
                
                # if sound_target_info is starting this frame...
                if sound_target_info.status == NOT_STARTED and tThisFlip >= 1-frameTolerance:
                    # keep track of start time/frame for later
                    sound_target_info.frameNStart = frameN  # exact frame index
                    sound_target_info.tStart = t  # local t and not account for scr refresh
                    sound_target_info.tStartRefresh = tThisFlipGlobal  # on global time
                    # add timestamp to datafile
                    thisExp.addData('sound_target_info.started', tThisFlipGlobal)
                    # update status
                    sound_target_info.status = STARTED
                    sound_target_info.play(when=win)  # sync with win flip
                
                # if sound_target_info is stopping this frame...
                if sound_target_info.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > sound_target_info.tStartRefresh + 5-frameTolerance or sound_target_info.isFinished:
                        # keep track of stop time/frame for later
                        sound_target_info.tStop = t  # not accounting for scr refresh
                        sound_target_info.tStopRefresh = tThisFlipGlobal  # on global time
                        sound_target_info.frameNStop = frameN  # exact frame index
                        # add timestamp to datafile
                        thisExp.timestampOnFlip(win, 'sound_target_info.stopped')
                        # update status
                        sound_target_info.status = FINISHED
                        sound_target_info.stop()
                
                # check for quit (typically the Esc key)
                if defaultKeyboard.getKeys(keyList=["escape"]):
                    thisExp.status = FINISHED
                if thisExp.status == FINISHED or endExpNow:
                    endExperiment(thisExp, win=win)
                    return
                # pause experiment here if requested
                if thisExp.status == PAUSED:
                    pauseExperiment(
                        thisExp=thisExp, 
                        win=win, 
                        timers=[routineTimer, globalClock], 
                        currentRoutine=Target_info,
                    )
                    # skip the frame we paused on
                    continue
                
                # check if all components have finished
                if not continueRoutine:  # a component has requested a forced-end of Routine
                    Target_info.forceEnded = routineForceEnded = True
                    break
                continueRoutine = False  # will revert to True if at least one component still running
                for thisComponent in Target_info.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "Target_info" ---
            for thisComponent in Target_info.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for Target_info
            Target_info.tStop = globalClock.getTime(format='float')
            Target_info.tStopRefresh = tThisFlipGlobal
            thisExp.addData('Target_info.stopped', Target_info.tStop)
            # Run 'End Routine' code from code_3
            trialNumber = trialNumber+1
            sound_target_info.pause()  # ensure sound has stopped at end of Routine
            # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
            if Target_info.maxDurationReached:
                routineTimer.addTime(-Target_info.maxDuration)
            elif Target_info.forceEnded:
                routineTimer.reset()
            else:
                routineTimer.addTime(-6.000000)
            # mark thisTrial_2 as finished
            if hasattr(thisTrial_2, 'status'):
                thisTrial_2.status = FINISHED
            # if awaiting a pause, pause now
            if trials_2.status == PAUSED:
                thisExp.status = PAUSED
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[globalClock], 
                )
                # once done pausing, restore running status
                trials_2.status = STARTED
            thisExp.nextEntry()
            
        # completed go_target repeats of 'trials_2'
        trials_2.status = FINISHED
        
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        
        # --- Prepare to start Routine "Instr_6" ---
        # create an object to store info about Routine Instr_6
        Instr_6 = data.Routine(
            name='Instr_6',
            components=[sound_pract_trunc_2, text_7],
        )
        Instr_6.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        sound_pract_trunc_2.setSound(syllable_path, hamming=True)
        sound_pract_trunc_2.setVolume(1.0, log=False)
        sound_pract_trunc_2.seek(0)
        text_7.setText(target)
        # Run 'Begin Routine' code from code_7
        # print(syllable_path)
        # store start times for Instr_6
        Instr_6.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        Instr_6.tStart = globalClock.getTime(format='float')
        Instr_6.status = STARTED
        thisExp.addData('Instr_6.started', Instr_6.tStart)
        Instr_6.maxDuration = 0.35
        # keep track of which components have finished
        Instr_6Components = Instr_6.components
        for thisComponent in Instr_6.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "Instr_6" ---
        Instr_6.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisInstr_loop_2, 'status') and thisInstr_loop_2.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            # is it time to end the Routine? (based on local clock)
            if tThisFlip > Instr_6.maxDuration-frameTolerance:
                Instr_6.maxDurationReached = True
                continueRoutine = False
            
            # *sound_pract_trunc_2* updates
            
            # if sound_pract_trunc_2 is starting this frame...
            if sound_pract_trunc_2.status == NOT_STARTED and tThisFlip >= 0.05-frameTolerance:
                # keep track of start time/frame for later
                sound_pract_trunc_2.frameNStart = frameN  # exact frame index
                sound_pract_trunc_2.tStart = t  # local t and not account for scr refresh
                sound_pract_trunc_2.tStartRefresh = tThisFlipGlobal  # on global time
                # add timestamp to datafile
                thisExp.addData('sound_pract_trunc_2.started', tThisFlipGlobal)
                # update status
                sound_pract_trunc_2.status = STARTED
                sound_pract_trunc_2.play(when=win)  # sync with win flip
            
            # if sound_pract_trunc_2 is stopping this frame...
            if sound_pract_trunc_2.status == STARTED:
                if bool(False) or sound_pract_trunc_2.isFinished:
                    # keep track of stop time/frame for later
                    sound_pract_trunc_2.tStop = t  # not accounting for scr refresh
                    sound_pract_trunc_2.tStopRefresh = tThisFlipGlobal  # on global time
                    sound_pract_trunc_2.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'sound_pract_trunc_2.stopped')
                    # update status
                    sound_pract_trunc_2.status = FINISHED
                    sound_pract_trunc_2.stop()
            
            # *text_7* updates
            
            # if text_7 is starting this frame...
            if text_7.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_7.frameNStart = frameN  # exact frame index
                text_7.tStart = t  # local t and not account for scr refresh
                text_7.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_7, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_7.started')
                # update status
                text_7.status = STARTED
                text_7.setAutoDraw(True)
            
            # if text_7 is active this frame...
            if text_7.status == STARTED:
                # update params
                pass
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=Instr_6,
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                Instr_6.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in Instr_6.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "Instr_6" ---
        for thisComponent in Instr_6.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for Instr_6
        Instr_6.tStop = globalClock.getTime(format='float')
        Instr_6.tStopRefresh = tThisFlipGlobal
        thisExp.addData('Instr_6.stopped', Instr_6.tStop)
        sound_pract_trunc_2.pause()  # ensure sound has stopped at end of Routine
        # Run 'End Routine' code from code_7
        trialNumber = trialNumber+1;
        
        
        
             
        
        
        # the Routine "Instr_6" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        # mark thisInstr_loop_2 as finished
        if hasattr(thisInstr_loop_2, 'status'):
            thisInstr_loop_2.status = FINISHED
        # if awaiting a pause, pause now
        if Instr_loop_2.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            Instr_loop_2.status = STARTED
        thisExp.nextEntry()
        
    # completed 1.0 repeats of 'Instr_loop_2'
    Instr_loop_2.status = FINISHED
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    # --- Prepare to start Routine "Instr_7" ---
    # create an object to store info about Routine Instr_7
    Instr_7 = data.Routine(
        name='Instr_7',
        components=[],
    )
    Instr_7.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from code_8
    trialNumber = 0;
    # store start times for Instr_7
    Instr_7.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    Instr_7.tStart = globalClock.getTime(format='float')
    Instr_7.status = STARTED
    thisExp.addData('Instr_7.started', Instr_7.tStart)
    Instr_7.maxDuration = None
    # keep track of which components have finished
    Instr_7Components = Instr_7.components
    for thisComponent in Instr_7.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "Instr_7" ---
    Instr_7.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=Instr_7,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            Instr_7.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in Instr_7.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "Instr_7" ---
    for thisComponent in Instr_7.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for Instr_7
    Instr_7.tStop = globalClock.getTime(format='float')
    Instr_7.tStopRefresh = tThisFlipGlobal
    thisExp.addData('Instr_7.stopped', Instr_7.tStop)
    thisExp.nextEntry()
    # the Routine "Instr_7" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # set up handler to look after randomisation of conditions etc
    Feedb_instr_loop = data.TrialHandler2(
        name='Feedb_instr_loop',
        nReps=feedb_instr_go, 
        method='random', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=[None], 
        seed=None, 
    )
    thisExp.addLoop(Feedb_instr_loop)  # add the loop to the experiment
    thisFeedb_instr_loop = Feedb_instr_loop.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisFeedb_instr_loop.rgb)
    if thisFeedb_instr_loop != None:
        for paramName in thisFeedb_instr_loop:
            globals()[paramName] = thisFeedb_instr_loop[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisFeedb_instr_loop in Feedb_instr_loop:
        Feedb_instr_loop.status = STARTED
        if hasattr(thisFeedb_instr_loop, 'status'):
            thisFeedb_instr_loop.status = STARTED
        currentLoop = Feedb_instr_loop
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisFeedb_instr_loop.rgb)
        if thisFeedb_instr_loop != None:
            for paramName in thisFeedb_instr_loop:
                globals()[paramName] = thisFeedb_instr_loop[paramName]
        
        # --- Prepare to start Routine "feedb_Instr" ---
        # create an object to store info about Routine feedb_Instr
        feedb_Instr = data.Routine(
            name='feedb_Instr',
            components=[pos_image, neg_image, Feedb_instr, Instr_feedb, instr_feedb_click],
        )
        feedb_Instr.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        pos_image.setImage(pos_feedback)
        neg_image.setImage(neg_feedback)
        # setup some python lists for storing info about the instr_feedb_click
        instr_feedb_click.x = []
        instr_feedb_click.y = []
        instr_feedb_click.leftButton = []
        instr_feedb_click.midButton = []
        instr_feedb_click.rightButton = []
        instr_feedb_click.time = []
        instr_feedb_click.clicked_name = []
        gotValidClick = False  # until a click is received
        # store start times for feedb_Instr
        feedb_Instr.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        feedb_Instr.tStart = globalClock.getTime(format='float')
        feedb_Instr.status = STARTED
        thisExp.addData('feedb_Instr.started', feedb_Instr.tStart)
        feedb_Instr.maxDuration = None
        # keep track of which components have finished
        feedb_InstrComponents = feedb_Instr.components
        for thisComponent in feedb_Instr.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "feedb_Instr" ---
        feedb_Instr.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisFeedb_instr_loop, 'status') and thisFeedb_instr_loop.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *pos_image* updates
            
            # if pos_image is starting this frame...
            if pos_image.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                pos_image.frameNStart = frameN  # exact frame index
                pos_image.tStart = t  # local t and not account for scr refresh
                pos_image.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(pos_image, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'pos_image.started')
                # update status
                pos_image.status = STARTED
                pos_image.setAutoDraw(True)
            
            # if pos_image is active this frame...
            if pos_image.status == STARTED:
                # update params
                pass
            
            # *neg_image* updates
            
            # if neg_image is starting this frame...
            if neg_image.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                neg_image.frameNStart = frameN  # exact frame index
                neg_image.tStart = t  # local t and not account for scr refresh
                neg_image.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(neg_image, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'neg_image.started')
                # update status
                neg_image.status = STARTED
                neg_image.setAutoDraw(True)
            
            # if neg_image is active this frame...
            if neg_image.status == STARTED:
                # update params
                pass
            
            # *Feedb_instr* updates
            
            # if Feedb_instr is starting this frame...
            if Feedb_instr.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                Feedb_instr.frameNStart = frameN  # exact frame index
                Feedb_instr.tStart = t  # local t and not account for scr refresh
                Feedb_instr.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(Feedb_instr, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'Feedb_instr.started')
                # update status
                Feedb_instr.status = STARTED
                Feedb_instr.setAutoDraw(True)
            
            # if Feedb_instr is active this frame...
            if Feedb_instr.status == STARTED:
                # update params
                pass
            
            # *Instr_feedb* updates
            
            # if Instr_feedb is starting this frame...
            if Instr_feedb.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                Instr_feedb.frameNStart = frameN  # exact frame index
                Instr_feedb.tStart = t  # local t and not account for scr refresh
                Instr_feedb.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(Instr_feedb, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'Instr_feedb.started')
                # update status
                Instr_feedb.status = STARTED
                Instr_feedb.setAutoDraw(True)
            
            # if Instr_feedb is active this frame...
            if Instr_feedb.status == STARTED:
                # update params
                pass
            # *instr_feedb_click* updates
            
            # if instr_feedb_click is starting this frame...
            if instr_feedb_click.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                instr_feedb_click.frameNStart = frameN  # exact frame index
                instr_feedb_click.tStart = t  # local t and not account for scr refresh
                instr_feedb_click.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(instr_feedb_click, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.addData('instr_feedb_click.started', t)
                # update status
                instr_feedb_click.status = STARTED
                instr_feedb_click.mouseClock.reset()
                prevButtonState = instr_feedb_click.getPressed()  # if button is down already this ISN'T a new click
            if instr_feedb_click.status == STARTED:  # only update if started and not finished!
                buttons = instr_feedb_click.getPressed()
                if buttons != prevButtonState:  # button state changed?
                    prevButtonState = buttons
                    if sum(buttons) > 0:  # state changed to a new click
                        # check if the mouse was inside our 'clickable' objects
                        gotValidClick = False
                        clickableList = environmenttools.getFromNames(Instr_feedb, namespace=locals())
                        for obj in clickableList:
                            # is this object clicked on?
                            if obj.contains(instr_feedb_click):
                                gotValidClick = True
                                instr_feedb_click.clicked_name.append(obj.name)
                        if not gotValidClick:
                            instr_feedb_click.clicked_name.append(None)
                        x, y = instr_feedb_click.getPos()
                        instr_feedb_click.x.append(x)
                        instr_feedb_click.y.append(y)
                        buttons = instr_feedb_click.getPressed()
                        instr_feedb_click.leftButton.append(buttons[0])
                        instr_feedb_click.midButton.append(buttons[1])
                        instr_feedb_click.rightButton.append(buttons[2])
                        instr_feedb_click.time.append(instr_feedb_click.mouseClock.getTime())
                        if gotValidClick:
                            continueRoutine = False  # end routine on response
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=feedb_Instr,
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                feedb_Instr.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in feedb_Instr.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "feedb_Instr" ---
        for thisComponent in feedb_Instr.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for feedb_Instr
        feedb_Instr.tStop = globalClock.getTime(format='float')
        feedb_Instr.tStopRefresh = tThisFlipGlobal
        thisExp.addData('feedb_Instr.stopped', feedb_Instr.tStop)
        # store data for Feedb_instr_loop (TrialHandler)
        Feedb_instr_loop.addData('instr_feedb_click.x', instr_feedb_click.x)
        Feedb_instr_loop.addData('instr_feedb_click.y', instr_feedb_click.y)
        Feedb_instr_loop.addData('instr_feedb_click.leftButton', instr_feedb_click.leftButton)
        Feedb_instr_loop.addData('instr_feedb_click.midButton', instr_feedb_click.midButton)
        Feedb_instr_loop.addData('instr_feedb_click.rightButton', instr_feedb_click.rightButton)
        Feedb_instr_loop.addData('instr_feedb_click.time', instr_feedb_click.time)
        Feedb_instr_loop.addData('instr_feedb_click.clicked_name', instr_feedb_click.clicked_name)
        # the Routine "feedb_Instr" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        # mark thisFeedb_instr_loop as finished
        if hasattr(thisFeedb_instr_loop, 'status'):
            thisFeedb_instr_loop.status = FINISHED
        # if awaiting a pause, pause now
        if Feedb_instr_loop.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            Feedb_instr_loop.status = STARTED
        thisExp.nextEntry()
        
    # completed feedb_instr_go repeats of 'Feedb_instr_loop'
    Feedb_instr_loop.status = FINISHED
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    # --- Prepare to start Routine "Instr_8" ---
    # create an object to store info about Routine Instr_8
    Instr_8 = data.Routine(
        name='Instr_8',
        components=[text_8Instr_8_text_1, Instr_8_text_2, click_instr_8],
    )
    Instr_8.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # setup some python lists for storing info about the click_instr_8
    click_instr_8.x = []
    click_instr_8.y = []
    click_instr_8.leftButton = []
    click_instr_8.midButton = []
    click_instr_8.rightButton = []
    click_instr_8.time = []
    click_instr_8.clicked_name = []
    gotValidClick = False  # until a click is received
    # store start times for Instr_8
    Instr_8.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    Instr_8.tStart = globalClock.getTime(format='float')
    Instr_8.status = STARTED
    thisExp.addData('Instr_8.started', Instr_8.tStart)
    Instr_8.maxDuration = None
    # keep track of which components have finished
    Instr_8Components = Instr_8.components
    for thisComponent in Instr_8.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "Instr_8" ---
    Instr_8.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text_8Instr_8_text_1* updates
        
        # if text_8Instr_8_text_1 is starting this frame...
        if text_8Instr_8_text_1.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_8Instr_8_text_1.frameNStart = frameN  # exact frame index
            text_8Instr_8_text_1.tStart = t  # local t and not account for scr refresh
            text_8Instr_8_text_1.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_8Instr_8_text_1, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_8Instr_8_text_1.started')
            # update status
            text_8Instr_8_text_1.status = STARTED
            text_8Instr_8_text_1.setAutoDraw(True)
        
        # if text_8Instr_8_text_1 is active this frame...
        if text_8Instr_8_text_1.status == STARTED:
            # update params
            pass
        
        # *Instr_8_text_2* updates
        
        # if Instr_8_text_2 is starting this frame...
        if Instr_8_text_2.status == NOT_STARTED and tThisFlip >= 2-frameTolerance:
            # keep track of start time/frame for later
            Instr_8_text_2.frameNStart = frameN  # exact frame index
            Instr_8_text_2.tStart = t  # local t and not account for scr refresh
            Instr_8_text_2.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(Instr_8_text_2, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'Instr_8_text_2.started')
            # update status
            Instr_8_text_2.status = STARTED
            Instr_8_text_2.setAutoDraw(True)
        
        # if Instr_8_text_2 is active this frame...
        if Instr_8_text_2.status == STARTED:
            # update params
            pass
        # *click_instr_8* updates
        
        # if click_instr_8 is starting this frame...
        if click_instr_8.status == NOT_STARTED and t >= 0-frameTolerance:
            # keep track of start time/frame for later
            click_instr_8.frameNStart = frameN  # exact frame index
            click_instr_8.tStart = t  # local t and not account for scr refresh
            click_instr_8.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(click_instr_8, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.addData('click_instr_8.started', t)
            # update status
            click_instr_8.status = STARTED
            click_instr_8.mouseClock.reset()
            prevButtonState = click_instr_8.getPressed()  # if button is down already this ISN'T a new click
        if click_instr_8.status == STARTED:  # only update if started and not finished!
            buttons = click_instr_8.getPressed()
            if buttons != prevButtonState:  # button state changed?
                prevButtonState = buttons
                if sum(buttons) > 0:  # state changed to a new click
                    # check if the mouse was inside our 'clickable' objects
                    gotValidClick = False
                    clickableList = environmenttools.getFromNames(Instr_8_text_2, namespace=locals())
                    for obj in clickableList:
                        # is this object clicked on?
                        if obj.contains(click_instr_8):
                            gotValidClick = True
                            click_instr_8.clicked_name.append(obj.name)
                    if not gotValidClick:
                        click_instr_8.clicked_name.append(None)
                    x, y = click_instr_8.getPos()
                    click_instr_8.x.append(x)
                    click_instr_8.y.append(y)
                    buttons = click_instr_8.getPressed()
                    click_instr_8.leftButton.append(buttons[0])
                    click_instr_8.midButton.append(buttons[1])
                    click_instr_8.rightButton.append(buttons[2])
                    click_instr_8.time.append(click_instr_8.mouseClock.getTime())
                    if gotValidClick:
                        continueRoutine = False  # end routine on response
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=Instr_8,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            Instr_8.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in Instr_8.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "Instr_8" ---
    for thisComponent in Instr_8.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for Instr_8
    Instr_8.tStop = globalClock.getTime(format='float')
    Instr_8.tStopRefresh = tThisFlipGlobal
    thisExp.addData('Instr_8.stopped', Instr_8.tStop)
    # store data for thisExp (ExperimentHandler)
    thisExp.addData('click_instr_8.x', click_instr_8.x)
    thisExp.addData('click_instr_8.y', click_instr_8.y)
    thisExp.addData('click_instr_8.leftButton', click_instr_8.leftButton)
    thisExp.addData('click_instr_8.midButton', click_instr_8.midButton)
    thisExp.addData('click_instr_8.rightButton', click_instr_8.rightButton)
    thisExp.addData('click_instr_8.time', click_instr_8.time)
    thisExp.addData('click_instr_8.clicked_name', click_instr_8.clicked_name)
    thisExp.nextEntry()
    # the Routine "Instr_8" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # set up handler to look after randomisation of conditions etc
    repeat_practice_loop = data.TrialHandler2(
        name='repeat_practice_loop',
        nReps=99.0, 
        method='sequential', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=[None], 
        seed=None, 
    )
    thisExp.addLoop(repeat_practice_loop)  # add the loop to the experiment
    thisRepeat_practice_loop = repeat_practice_loop.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisRepeat_practice_loop.rgb)
    if thisRepeat_practice_loop != None:
        for paramName in thisRepeat_practice_loop:
            globals()[paramName] = thisRepeat_practice_loop[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisRepeat_practice_loop in repeat_practice_loop:
        repeat_practice_loop.status = STARTED
        if hasattr(thisRepeat_practice_loop, 'status'):
            thisRepeat_practice_loop.status = STARTED
        currentLoop = repeat_practice_loop
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisRepeat_practice_loop.rgb)
        if thisRepeat_practice_loop != None:
            for paramName in thisRepeat_practice_loop:
                globals()[paramName] = thisRepeat_practice_loop[paramName]
        
        # set up handler to look after randomisation of conditions etc
        practice_loop = data.TrialHandler2(
            name='practice_loop',
            nReps=1.0, 
            method='sequential', 
            extraInfo=expInfo, 
            originPath=-1, 
            trialList=data.importConditions(practice_stream), 
            seed=None, 
        )
        thisExp.addLoop(practice_loop)  # add the loop to the experiment
        thisPractice_loop = practice_loop.trialList[0]  # so we can initialise stimuli with some values
        # abbreviate parameter names if possible (e.g. rgb = thisPractice_loop.rgb)
        if thisPractice_loop != None:
            for paramName in thisPractice_loop:
                globals()[paramName] = thisPractice_loop[paramName]
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        
        for thisPractice_loop in practice_loop:
            practice_loop.status = STARTED
            if hasattr(thisPractice_loop, 'status'):
                thisPractice_loop.status = STARTED
            currentLoop = practice_loop
            thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
            if thisSession is not None:
                # if running in a Session with a Liaison client, send data up to now
                thisSession.sendExperimentData()
            # abbreviate parameter names if possible (e.g. rgb = thisPractice_loop.rgb)
            if thisPractice_loop != None:
                for paramName in thisPractice_loop:
                    globals()[paramName] = thisPractice_loop[paramName]
            
            # --- Prepare to start Routine "go_routine" ---
            # create an object to store info about Routine go_routine
            go_routine = data.Routine(
                name='go_routine',
                components=[],
            )
            go_routine.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            # Run 'Begin Routine' code from code_5
            
            
            
            # store start times for go_routine
            go_routine.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            go_routine.tStart = globalClock.getTime(format='float')
            go_routine.status = STARTED
            thisExp.addData('go_routine.started', go_routine.tStart)
            go_routine.maxDuration = None
            # keep track of which components have finished
            go_routineComponents = go_routine.components
            for thisComponent in go_routine.components:
                thisComponent.tStart = None
                thisComponent.tStop = None
                thisComponent.tStartRefresh = None
                thisComponent.tStopRefresh = None
                if hasattr(thisComponent, 'status'):
                    thisComponent.status = NOT_STARTED
            # reset timers
            t = 0
            _timeToFirstFrame = win.getFutureFlipTime(clock="now")
            frameN = -1
            
            # --- Run Routine "go_routine" ---
            go_routine.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine:
                # if trial has changed, end Routine now
                if hasattr(thisPractice_loop, 'status') and thisPractice_loop.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                # Run 'Each Frame' code from code_5
                if trialNumber == 0:
                   go_target = 1
                else:
                   go_target =0
                    
                
                # check for quit (typically the Esc key)
                if defaultKeyboard.getKeys(keyList=["escape"]):
                    thisExp.status = FINISHED
                if thisExp.status == FINISHED or endExpNow:
                    endExperiment(thisExp, win=win)
                    return
                # pause experiment here if requested
                if thisExp.status == PAUSED:
                    pauseExperiment(
                        thisExp=thisExp, 
                        win=win, 
                        timers=[routineTimer, globalClock], 
                        currentRoutine=go_routine,
                    )
                    # skip the frame we paused on
                    continue
                
                # check if all components have finished
                if not continueRoutine:  # a component has requested a forced-end of Routine
                    go_routine.forceEnded = routineForceEnded = True
                    break
                continueRoutine = False  # will revert to True if at least one component still running
                for thisComponent in go_routine.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "go_routine" ---
            for thisComponent in go_routine.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for go_routine
            go_routine.tStop = globalClock.getTime(format='float')
            go_routine.tStopRefresh = tThisFlipGlobal
            thisExp.addData('go_routine.stopped', go_routine.tStop)
            # the Routine "go_routine" was not non-slip safe, so reset the non-slip timer
            routineTimer.reset()
            
            # set up handler to look after randomisation of conditions etc
            practice_trials = data.TrialHandler2(
                name='practice_trials',
                nReps=go_target, 
                method='sequential', 
                extraInfo=expInfo, 
                originPath=-1, 
                trialList=[None], 
                seed=12345, 
            )
            thisExp.addLoop(practice_trials)  # add the loop to the experiment
            thisPractice_trial = practice_trials.trialList[0]  # so we can initialise stimuli with some values
            # abbreviate parameter names if possible (e.g. rgb = thisPractice_trial.rgb)
            if thisPractice_trial != None:
                for paramName in thisPractice_trial:
                    globals()[paramName] = thisPractice_trial[paramName]
            if thisSession is not None:
                # if running in a Session with a Liaison client, send data up to now
                thisSession.sendExperimentData()
            
            for thisPractice_trial in practice_trials:
                practice_trials.status = STARTED
                if hasattr(thisPractice_trial, 'status'):
                    thisPractice_trial.status = STARTED
                currentLoop = practice_trials
                thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
                if thisSession is not None:
                    # if running in a Session with a Liaison client, send data up to now
                    thisSession.sendExperimentData()
                # abbreviate parameter names if possible (e.g. rgb = thisPractice_trial.rgb)
                if thisPractice_trial != None:
                    for paramName in thisPractice_trial:
                        globals()[paramName] = thisPractice_trial[paramName]
                
                # --- Prepare to start Routine "Target_info" ---
                # create an object to store info about Routine Target_info
                Target_info = data.Routine(
                    name='Target_info',
                    components=[text_2, target_wind, sound_target_info],
                )
                Target_info.status = NOT_STARTED
                continueRoutine = True
                # update component parameters for each repeat
                # Run 'Begin Routine' code from code_3
                
                # clear the events
                event.clearEvents()
                
                #f thisN != 0:
                #    continueRoutine = False  # This will stop the routine from continuing
                    
                c_target_path = target_syll_path +target+".mp3"
                
                # print(c_target_path)
                
                # print("target is" + target)
                text_2.setText('The target of this trial is\n\n\n')
                target_wind.setText(target)
                sound_target_info.setSound(c_target_path, secs=5, hamming=True)
                sound_target_info.setVolume(1.0, log=False)
                sound_target_info.seek(0)
                # store start times for Target_info
                Target_info.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
                Target_info.tStart = globalClock.getTime(format='float')
                Target_info.status = STARTED
                thisExp.addData('Target_info.started', Target_info.tStart)
                Target_info.maxDuration = None
                # keep track of which components have finished
                Target_infoComponents = Target_info.components
                for thisComponent in Target_info.components:
                    thisComponent.tStart = None
                    thisComponent.tStop = None
                    thisComponent.tStartRefresh = None
                    thisComponent.tStopRefresh = None
                    if hasattr(thisComponent, 'status'):
                        thisComponent.status = NOT_STARTED
                # reset timers
                t = 0
                _timeToFirstFrame = win.getFutureFlipTime(clock="now")
                frameN = -1
                
                # --- Run Routine "Target_info" ---
                Target_info.forceEnded = routineForceEnded = not continueRoutine
                while continueRoutine and routineTimer.getTime() < 6.0:
                    # if trial has changed, end Routine now
                    if hasattr(thisPractice_trial, 'status') and thisPractice_trial.status == STOPPING:
                        continueRoutine = False
                    # get current time
                    t = routineTimer.getTime()
                    tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                    tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                    frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                    # update/draw components on each frame
                    
                    # *text_2* updates
                    
                    # if text_2 is starting this frame...
                    if text_2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                        # keep track of start time/frame for later
                        text_2.frameNStart = frameN  # exact frame index
                        text_2.tStart = t  # local t and not account for scr refresh
                        text_2.tStartRefresh = tThisFlipGlobal  # on global time
                        win.timeOnFlip(text_2, 'tStartRefresh')  # time at next scr refresh
                        # add timestamp to datafile
                        thisExp.timestampOnFlip(win, 'text_2.started')
                        # update status
                        text_2.status = STARTED
                        text_2.setAutoDraw(True)
                    
                    # if text_2 is active this frame...
                    if text_2.status == STARTED:
                        # update params
                        pass
                    
                    # if text_2 is stopping this frame...
                    if text_2.status == STARTED:
                        # is it time to stop? (based on global clock, using actual start)
                        if tThisFlipGlobal > text_2.tStartRefresh + 6-frameTolerance:
                            # keep track of stop time/frame for later
                            text_2.tStop = t  # not accounting for scr refresh
                            text_2.tStopRefresh = tThisFlipGlobal  # on global time
                            text_2.frameNStop = frameN  # exact frame index
                            # add timestamp to datafile
                            thisExp.timestampOnFlip(win, 'text_2.stopped')
                            # update status
                            text_2.status = FINISHED
                            text_2.setAutoDraw(False)
                    
                    # *target_wind* updates
                    
                    # if target_wind is starting this frame...
                    if target_wind.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                        # keep track of start time/frame for later
                        target_wind.frameNStart = frameN  # exact frame index
                        target_wind.tStart = t  # local t and not account for scr refresh
                        target_wind.tStartRefresh = tThisFlipGlobal  # on global time
                        win.timeOnFlip(target_wind, 'tStartRefresh')  # time at next scr refresh
                        # add timestamp to datafile
                        thisExp.timestampOnFlip(win, 'target_wind.started')
                        # update status
                        target_wind.status = STARTED
                        target_wind.setAutoDraw(True)
                    
                    # if target_wind is active this frame...
                    if target_wind.status == STARTED:
                        # update params
                        pass
                    
                    # if target_wind is stopping this frame...
                    if target_wind.status == STARTED:
                        # is it time to stop? (based on global clock, using actual start)
                        if tThisFlipGlobal > target_wind.tStartRefresh + 6-frameTolerance:
                            # keep track of stop time/frame for later
                            target_wind.tStop = t  # not accounting for scr refresh
                            target_wind.tStopRefresh = tThisFlipGlobal  # on global time
                            target_wind.frameNStop = frameN  # exact frame index
                            # add timestamp to datafile
                            thisExp.timestampOnFlip(win, 'target_wind.stopped')
                            # update status
                            target_wind.status = FINISHED
                            target_wind.setAutoDraw(False)
                    
                    # *sound_target_info* updates
                    
                    # if sound_target_info is starting this frame...
                    if sound_target_info.status == NOT_STARTED and tThisFlip >= 1-frameTolerance:
                        # keep track of start time/frame for later
                        sound_target_info.frameNStart = frameN  # exact frame index
                        sound_target_info.tStart = t  # local t and not account for scr refresh
                        sound_target_info.tStartRefresh = tThisFlipGlobal  # on global time
                        # add timestamp to datafile
                        thisExp.addData('sound_target_info.started', tThisFlipGlobal)
                        # update status
                        sound_target_info.status = STARTED
                        sound_target_info.play(when=win)  # sync with win flip
                    
                    # if sound_target_info is stopping this frame...
                    if sound_target_info.status == STARTED:
                        # is it time to stop? (based on global clock, using actual start)
                        if tThisFlipGlobal > sound_target_info.tStartRefresh + 5-frameTolerance or sound_target_info.isFinished:
                            # keep track of stop time/frame for later
                            sound_target_info.tStop = t  # not accounting for scr refresh
                            sound_target_info.tStopRefresh = tThisFlipGlobal  # on global time
                            sound_target_info.frameNStop = frameN  # exact frame index
                            # add timestamp to datafile
                            thisExp.timestampOnFlip(win, 'sound_target_info.stopped')
                            # update status
                            sound_target_info.status = FINISHED
                            sound_target_info.stop()
                    
                    # check for quit (typically the Esc key)
                    if defaultKeyboard.getKeys(keyList=["escape"]):
                        thisExp.status = FINISHED
                    if thisExp.status == FINISHED or endExpNow:
                        endExperiment(thisExp, win=win)
                        return
                    # pause experiment here if requested
                    if thisExp.status == PAUSED:
                        pauseExperiment(
                            thisExp=thisExp, 
                            win=win, 
                            timers=[routineTimer, globalClock], 
                            currentRoutine=Target_info,
                        )
                        # skip the frame we paused on
                        continue
                    
                    # check if all components have finished
                    if not continueRoutine:  # a component has requested a forced-end of Routine
                        Target_info.forceEnded = routineForceEnded = True
                        break
                    continueRoutine = False  # will revert to True if at least one component still running
                    for thisComponent in Target_info.components:
                        if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                            continueRoutine = True
                            break  # at least one component has not yet finished
                    
                    # refresh the screen
                    if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                        win.flip()
                
                # --- Ending Routine "Target_info" ---
                for thisComponent in Target_info.components:
                    if hasattr(thisComponent, "setAutoDraw"):
                        thisComponent.setAutoDraw(False)
                # store stop times for Target_info
                Target_info.tStop = globalClock.getTime(format='float')
                Target_info.tStopRefresh = tThisFlipGlobal
                thisExp.addData('Target_info.stopped', Target_info.tStop)
                # Run 'End Routine' code from code_3
                trialNumber = trialNumber+1
                sound_target_info.pause()  # ensure sound has stopped at end of Routine
                # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
                if Target_info.maxDurationReached:
                    routineTimer.addTime(-Target_info.maxDuration)
                elif Target_info.forceEnded:
                    routineTimer.reset()
                else:
                    routineTimer.addTime(-6.000000)
                # mark thisPractice_trial as finished
                if hasattr(thisPractice_trial, 'status'):
                    thisPractice_trial.status = FINISHED
                # if awaiting a pause, pause now
                if practice_trials.status == PAUSED:
                    thisExp.status = PAUSED
                    pauseExperiment(
                        thisExp=thisExp, 
                        win=win, 
                        timers=[globalClock], 
                    )
                    # once done pausing, restore running status
                    practice_trials.status = STARTED
                thisExp.nextEntry()
                
            # completed go_target repeats of 'practice_trials'
            practice_trials.status = FINISHED
            
            if thisSession is not None:
                # if running in a Session with a Liaison client, send data up to now
                thisSession.sendExperimentData()
            
            # --- Prepare to start Routine "Trial" ---
            # create an object to store info about Routine Trial
            Trial = data.Routine(
                name='Trial',
                components=[Syllable, key_resp, target_syll, feedb_image],
            )
            Trial.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            Syllable.setSound(syllable_path, secs=21, hamming=True)
            Syllable.setVolume(1.0, log=False)
            Syllable.seek(0)
            # create starting attributes for key_resp
            key_resp.keys = []
            key_resp.rt = []
            _key_resp_allKeys = []
            target_syll.setText(target)
            # Run 'Begin Routine' code from code_6
            # set up the accuracy to None
            #accuracy = None
            
            
            # if the syllable is the target, reset the clock
            if is_target == 1:
                is_recording=True # record the key presses for accuracy
                TargetClock.reset() # start the clock
                target_pos = syllable_pos # repeat the position of the target
                target_rep = repetition # repeat the repetition of the word of the target
                
            feedb_image.setImage('empty.png')
            # store start times for Trial
            Trial.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            Trial.tStart = globalClock.getTime(format='float')
            Trial.status = STARTED
            thisExp.addData('Trial.started', Trial.tStart)
            Trial.maxDuration = 0.35
            # keep track of which components have finished
            TrialComponents = Trial.components
            for thisComponent in Trial.components:
                thisComponent.tStart = None
                thisComponent.tStop = None
                thisComponent.tStartRefresh = None
                thisComponent.tStopRefresh = None
                if hasattr(thisComponent, 'status'):
                    thisComponent.status = NOT_STARTED
            # reset timers
            t = 0
            _timeToFirstFrame = win.getFutureFlipTime(clock="now")
            frameN = -1
            
            # --- Run Routine "Trial" ---
            Trial.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine:
                # if trial has changed, end Routine now
                if hasattr(thisPractice_loop, 'status') and thisPractice_loop.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                # is it time to end the Routine? (based on local clock)
                if tThisFlip > Trial.maxDuration-frameTolerance:
                    Trial.maxDurationReached = True
                    continueRoutine = False
                
                # *Syllable* updates
                
                # if Syllable is starting this frame...
                if Syllable.status == NOT_STARTED and frameN >= 3:
                    # keep track of start time/frame for later
                    Syllable.frameNStart = frameN  # exact frame index
                    Syllable.tStart = t  # local t and not account for scr refresh
                    Syllable.tStartRefresh = tThisFlipGlobal  # on global time
                    # add timestamp to datafile
                    thisExp.addData('Syllable.started', tThisFlipGlobal)
                    # update status
                    Syllable.status = STARTED
                    Syllable.play(when=win)  # sync with win flip
                
                # if Syllable is stopping this frame...
                if Syllable.status == STARTED:
                    if frameN >= (Syllable.frameNStart + 21) or Syllable.isFinished:
                        # keep track of stop time/frame for later
                        Syllable.tStop = t  # not accounting for scr refresh
                        Syllable.tStopRefresh = tThisFlipGlobal  # on global time
                        Syllable.frameNStop = frameN  # exact frame index
                        # add timestamp to datafile
                        thisExp.timestampOnFlip(win, 'Syllable.stopped')
                        # update status
                        Syllable.status = FINISHED
                        Syllable.stop()
                
                # *key_resp* updates
                waitOnFlip = False
                
                # if key_resp is starting this frame...
                if key_resp.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                    # keep track of start time/frame for later
                    key_resp.frameNStart = frameN  # exact frame index
                    key_resp.tStart = t  # local t and not account for scr refresh
                    key_resp.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(key_resp, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'key_resp.started')
                    # update status
                    key_resp.status = STARTED
                    # keyboard checking is just starting
                    waitOnFlip = True
                    win.callOnFlip(key_resp.clock.reset)  # t=0 on next screen flip
                    win.callOnFlip(key_resp.clearEvents, eventType='keyboard')  # clear events on next screen flip
                if key_resp.status == STARTED and not waitOnFlip:
                    theseKeys = key_resp.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
                    _key_resp_allKeys.extend(theseKeys)
                    if len(_key_resp_allKeys):
                        key_resp.keys = [key.name for key in _key_resp_allKeys]  # storing all keys
                        key_resp.rt = [key.rt for key in _key_resp_allKeys]
                        key_resp.duration = [key.duration for key in _key_resp_allKeys]
                
                # *target_syll* updates
                
                # if target_syll is starting this frame...
                if target_syll.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    target_syll.frameNStart = frameN  # exact frame index
                    target_syll.tStart = t  # local t and not account for scr refresh
                    target_syll.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(target_syll, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'target_syll.started')
                    # update status
                    target_syll.status = STARTED
                    target_syll.setAutoDraw(True)
                
                # if target_syll is active this frame...
                if target_syll.status == STARTED:
                    # update params
                    pass
                # Run 'Each Frame' code from code_6
                if show_image == False:
                   feedb_image.setAutoDraw(False)
                
                # Get key presses for the spacebar, with timestamps based on TargetClock
                
                if is_recording==True:
                 #accuracy = 0
                 keys = event.getKeys(keyList=['space'])
                 if keys:
                      RT = TargetClock.getTime()
                      thisExp.addData('RTms', RT*1000)
                      is_recording=False # stop recording until the next key press
                      ImageTimerClock.reset() # for rthe presentation of feedbac
                      show_image = True
                      if RT*1000 > 1200:
                        accuracy = 0
                        feedb_image.setImage(neg_feedback)  # Show your image
                        #feedb_image.setAutoDraw(True)  # Hide the image at the start
                        thisExp.addData('accuracy', accuracy)
                        resp_corr.append(accuracy) # append accuracy
                      elif RT*1000 <= 1200:
                        accuracy = 1
                        feedb_image.setImage(pos_feedback)  # Show your imagec
                        #feedb_image.setAutoDraw(True)
                        thisExp.addData('accuracy', accuracy)
                        resp_corr.append(accuracy) # append accuracy
                      feedb_image.setAutoDraw(True)
                 elif TargetClock.getTime()*1000> 1200:
                     accuracy = 0
                     is_recording=False 
                     feedb_image.setImage(neg_feedback)  # Show your image
                     feedb_image.setAutoDraw(True)  # Hide the image at the start
                     ImageTimerClock.reset() # for rthe presentation of feedbac
                     show_image = True
                     thisExp.addData('accuracy', accuracy)
                     resp_corr.append(accuracy) # append accuracy
                 event.clearEvents()
                 
                else:
                   keys = event.getKeys(keyList=['space'])
                   accuracy = 0
                   if keys:
                    ImageTimerClock.reset()
                    show_image = True
                    #feedb_image = "thumb_down.png"
                    feedb_image.setImage(neg_feedback)  # Show your image
                    feedb_image.setAutoDraw(True)
                    event.clearEvents() 
                     
                
                
                # add the time to the timer of the image
                if show_image == True:
                 time_image = ImageTimerClock.getTime()*1000 # for rthe presentation of feedbac
                 if time_image>= 500:
                   feedb_image.setAutoDraw(False)  # Hide the image at the start
                   show_image= False
                   ImageTimerClock.reset() # start the clock
                
                
                
                
                
                # *feedb_image* updates
                
                # if feedb_image is starting this frame...
                if feedb_image.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    feedb_image.frameNStart = frameN  # exact frame index
                    feedb_image.tStart = t  # local t and not account for scr refresh
                    feedb_image.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(feedb_image, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'feedb_image.started')
                    # update status
                    feedb_image.status = STARTED
                    feedb_image.setAutoDraw(True)
                
                # if feedb_image is active this frame...
                if feedb_image.status == STARTED:
                    # update params
                    pass
                
                # check for quit (typically the Esc key)
                if defaultKeyboard.getKeys(keyList=["escape"]):
                    thisExp.status = FINISHED
                if thisExp.status == FINISHED or endExpNow:
                    endExperiment(thisExp, win=win)
                    return
                # pause experiment here if requested
                if thisExp.status == PAUSED:
                    pauseExperiment(
                        thisExp=thisExp, 
                        win=win, 
                        timers=[routineTimer, globalClock], 
                        currentRoutine=Trial,
                    )
                    # skip the frame we paused on
                    continue
                
                # check if all components have finished
                if not continueRoutine:  # a component has requested a forced-end of Routine
                    Trial.forceEnded = routineForceEnded = True
                    break
                continueRoutine = False  # will revert to True if at least one component still running
                for thisComponent in Trial.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "Trial" ---
            for thisComponent in Trial.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for Trial
            Trial.tStop = globalClock.getTime(format='float')
            Trial.tStopRefresh = tThisFlipGlobal
            thisExp.addData('Trial.stopped', Trial.tStop)
            # check responses
            if key_resp.keys in ['', [], None]:  # No response was made
                key_resp.keys = None
            practice_loop.addData('key_resp.keys',key_resp.keys)
            if key_resp.keys != None:  # we had a response
                practice_loop.addData('key_resp.rt', key_resp.rt)
                practice_loop.addData('key_resp.duration', key_resp.duration)
            # Run 'End Routine' code from code_6
            trialNumber = trialNumber+1;
            
            # show feedback
            print(accuracy)
            
                 
            
            
            thisExp.addData('target_pos', target_pos)
            thisExp.addData('target_rep', target_rep)
            
            # append the correct response
            
            
            
            
            # the Routine "Trial" was not non-slip safe, so reset the non-slip timer
            routineTimer.reset()
            
            # --- Prepare to start Routine "break_loop" ---
            # create an object to store info about Routine break_loop
            break_loop = data.Routine(
                name='break_loop',
                components=[],
            )
            break_loop.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            # Run 'Begin Routine' code from break_loop_2
            
            respcorrsSum=sum(resp_corr)
            accuracy_pract=float(respcorrsSum)/4
            perCorr= str((accuracy_pract*100))
            msg= "You got %s %% of the target syllables.\n\n Please approach the experimenter and click HERE to continue with the task" % perCorr
            
            # reset the accuracy
            resp_corr = [0, 0];
            # store start times for break_loop
            break_loop.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            break_loop.tStart = globalClock.getTime(format='float')
            break_loop.status = STARTED
            thisExp.addData('break_loop.started', break_loop.tStart)
            break_loop.maxDuration = None
            # keep track of which components have finished
            break_loopComponents = break_loop.components
            for thisComponent in break_loop.components:
                thisComponent.tStart = None
                thisComponent.tStop = None
                thisComponent.tStartRefresh = None
                thisComponent.tStopRefresh = None
                if hasattr(thisComponent, 'status'):
                    thisComponent.status = NOT_STARTED
            # reset timers
            t = 0
            _timeToFirstFrame = win.getFutureFlipTime(clock="now")
            frameN = -1
            
            # --- Run Routine "break_loop" ---
            break_loop.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine:
                # if trial has changed, end Routine now
                if hasattr(thisPractice_loop, 'status') and thisPractice_loop.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                
                # check for quit (typically the Esc key)
                if defaultKeyboard.getKeys(keyList=["escape"]):
                    thisExp.status = FINISHED
                if thisExp.status == FINISHED or endExpNow:
                    endExperiment(thisExp, win=win)
                    return
                # pause experiment here if requested
                if thisExp.status == PAUSED:
                    pauseExperiment(
                        thisExp=thisExp, 
                        win=win, 
                        timers=[routineTimer, globalClock], 
                        currentRoutine=break_loop,
                    )
                    # skip the frame we paused on
                    continue
                
                # check if all components have finished
                if not continueRoutine:  # a component has requested a forced-end of Routine
                    break_loop.forceEnded = routineForceEnded = True
                    break
                continueRoutine = False  # will revert to True if at least one component still running
                for thisComponent in break_loop.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "break_loop" ---
            for thisComponent in break_loop.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for break_loop
            break_loop.tStop = globalClock.getTime(format='float')
            break_loop.tStopRefresh = tThisFlipGlobal
            thisExp.addData('break_loop.stopped', break_loop.tStop)
            # the Routine "break_loop" was not non-slip safe, so reset the non-slip timer
            routineTimer.reset()
            # mark thisPractice_loop as finished
            if hasattr(thisPractice_loop, 'status'):
                thisPractice_loop.status = FINISHED
            # if awaiting a pause, pause now
            if practice_loop.status == PAUSED:
                thisExp.status = PAUSED
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[globalClock], 
                )
                # once done pausing, restore running status
                practice_loop.status = STARTED
            thisExp.nextEntry()
            
        # completed 1.0 repeats of 'practice_loop'
        practice_loop.status = FINISHED
        
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        
        # --- Prepare to start Routine "repeat_practice" ---
        # create an object to store info about Routine repeat_practice
        repeat_practice = data.Routine(
            name='repeat_practice',
            components=[practice_message, repeat_pract_mouse, repeat_practice_resp, practice_message_2],
        )
        repeat_practice.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        practice_message.setText(msg)
        # setup some python lists for storing info about the repeat_pract_mouse
        repeat_pract_mouse.x = []
        repeat_pract_mouse.y = []
        repeat_pract_mouse.leftButton = []
        repeat_pract_mouse.midButton = []
        repeat_pract_mouse.rightButton = []
        repeat_pract_mouse.time = []
        repeat_pract_mouse.clicked_name = []
        gotValidClick = False  # until a click is received
        # create starting attributes for repeat_practice_resp
        repeat_practice_resp.keys = []
        repeat_practice_resp.rt = []
        _repeat_practice_resp_allKeys = []
        practice_message_2.setText('Click HERE to go through the practice trial again')
        # store start times for repeat_practice
        repeat_practice.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        repeat_practice.tStart = globalClock.getTime(format='float')
        repeat_practice.status = STARTED
        thisExp.addData('repeat_practice.started', repeat_practice.tStart)
        repeat_practice.maxDuration = None
        # keep track of which components have finished
        repeat_practiceComponents = repeat_practice.components
        for thisComponent in repeat_practice.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "repeat_practice" ---
        repeat_practice.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisRepeat_practice_loop, 'status') and thisRepeat_practice_loop.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *practice_message* updates
            
            # if practice_message is starting this frame...
            if practice_message.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                practice_message.frameNStart = frameN  # exact frame index
                practice_message.tStart = t  # local t and not account for scr refresh
                practice_message.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(practice_message, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'practice_message.started')
                # update status
                practice_message.status = STARTED
                practice_message.setAutoDraw(True)
            
            # if practice_message is active this frame...
            if practice_message.status == STARTED:
                # update params
                pass
            # *repeat_pract_mouse* updates
            
            # if repeat_pract_mouse is starting this frame...
            if repeat_pract_mouse.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                repeat_pract_mouse.frameNStart = frameN  # exact frame index
                repeat_pract_mouse.tStart = t  # local t and not account for scr refresh
                repeat_pract_mouse.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(repeat_pract_mouse, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.addData('repeat_pract_mouse.started', t)
                # update status
                repeat_pract_mouse.status = STARTED
                repeat_pract_mouse.mouseClock.reset()
                prevButtonState = repeat_pract_mouse.getPressed()  # if button is down already this ISN'T a new click
            if repeat_pract_mouse.status == STARTED:  # only update if started and not finished!
                buttons = repeat_pract_mouse.getPressed()
                if buttons != prevButtonState:  # button state changed?
                    prevButtonState = buttons
                    if sum(buttons) > 0:  # state changed to a new click
                        # check if the mouse was inside our 'clickable' objects
                        gotValidClick = False
                        clickableList = environmenttools.getFromNames([practice_message, practice_message_2], namespace=locals())
                        for obj in clickableList:
                            # is this object clicked on?
                            if obj.contains(repeat_pract_mouse):
                                gotValidClick = True
                                repeat_pract_mouse.clicked_name.append(obj.name)
                        if not gotValidClick:
                            repeat_pract_mouse.clicked_name.append(None)
                        x, y = repeat_pract_mouse.getPos()
                        repeat_pract_mouse.x.append(x)
                        repeat_pract_mouse.y.append(y)
                        buttons = repeat_pract_mouse.getPressed()
                        repeat_pract_mouse.leftButton.append(buttons[0])
                        repeat_pract_mouse.midButton.append(buttons[1])
                        repeat_pract_mouse.rightButton.append(buttons[2])
                        repeat_pract_mouse.time.append(repeat_pract_mouse.mouseClock.getTime())
                        if gotValidClick:
                            continueRoutine = False  # end routine on response
            
            # *repeat_practice_resp* updates
            waitOnFlip = False
            
            # if repeat_practice_resp is starting this frame...
            if repeat_practice_resp.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                repeat_practice_resp.frameNStart = frameN  # exact frame index
                repeat_practice_resp.tStart = t  # local t and not account for scr refresh
                repeat_practice_resp.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(repeat_practice_resp, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'repeat_practice_resp.started')
                # update status
                repeat_practice_resp.status = STARTED
                # keyboard checking is just starting
                waitOnFlip = True
                win.callOnFlip(repeat_practice_resp.clock.reset)  # t=0 on next screen flip
                win.callOnFlip(repeat_practice_resp.clearEvents, eventType='keyboard')  # clear events on next screen flip
            if repeat_practice_resp.status == STARTED and not waitOnFlip:
                theseKeys = repeat_practice_resp.getKeys(keyList=['j'], ignoreKeys=["escape"], waitRelease=False)
                _repeat_practice_resp_allKeys.extend(theseKeys)
                if len(_repeat_practice_resp_allKeys):
                    repeat_practice_resp.keys = _repeat_practice_resp_allKeys[-1].name  # just the last key pressed
                    repeat_practice_resp.rt = _repeat_practice_resp_allKeys[-1].rt
                    repeat_practice_resp.duration = _repeat_practice_resp_allKeys[-1].duration
                    # a response ends the routine
                    continueRoutine = False
            # Run 'Each Frame' code from repeat_pract
            if repeat_pract_mouse.isPressedIn(practice_message):
                print("don't repeat the routine")
                repeat_practice_loop.finished=True
            # print(repeat_pract_mouse.clicked_name)
            
            
            # *practice_message_2* updates
            
            # if practice_message_2 is starting this frame...
            if practice_message_2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                practice_message_2.frameNStart = frameN  # exact frame index
                practice_message_2.tStart = t  # local t and not account for scr refresh
                practice_message_2.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(practice_message_2, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'practice_message_2.started')
                # update status
                practice_message_2.status = STARTED
                practice_message_2.setAutoDraw(True)
            
            # if practice_message_2 is active this frame...
            if practice_message_2.status == STARTED:
                # update params
                pass
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=repeat_practice,
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                repeat_practice.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in repeat_practice.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "repeat_practice" ---
        for thisComponent in repeat_practice.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for repeat_practice
        repeat_practice.tStop = globalClock.getTime(format='float')
        repeat_practice.tStopRefresh = tThisFlipGlobal
        thisExp.addData('repeat_practice.stopped', repeat_practice.tStop)
        # store data for repeat_practice_loop (TrialHandler)
        repeat_practice_loop.addData('repeat_pract_mouse.x', repeat_pract_mouse.x)
        repeat_practice_loop.addData('repeat_pract_mouse.y', repeat_pract_mouse.y)
        repeat_practice_loop.addData('repeat_pract_mouse.leftButton', repeat_pract_mouse.leftButton)
        repeat_practice_loop.addData('repeat_pract_mouse.midButton', repeat_pract_mouse.midButton)
        repeat_practice_loop.addData('repeat_pract_mouse.rightButton', repeat_pract_mouse.rightButton)
        repeat_practice_loop.addData('repeat_pract_mouse.time', repeat_pract_mouse.time)
        repeat_practice_loop.addData('repeat_pract_mouse.clicked_name', repeat_pract_mouse.clicked_name)
        # check responses
        if repeat_practice_resp.keys in ['', [], None]:  # No response was made
            repeat_practice_resp.keys = None
        repeat_practice_loop.addData('repeat_practice_resp.keys',repeat_practice_resp.keys)
        if repeat_practice_resp.keys != None:  # we had a response
            repeat_practice_loop.addData('repeat_practice_resp.rt', repeat_practice_resp.rt)
            repeat_practice_loop.addData('repeat_practice_resp.duration', repeat_practice_resp.duration)
        # Run 'End Routine' code from repeat_pract
        trialNumber =0
        resp_corr = [0,0]
        # the Routine "repeat_practice" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        # mark thisRepeat_practice_loop as finished
        if hasattr(thisRepeat_practice_loop, 'status'):
            thisRepeat_practice_loop.status = FINISHED
        # if awaiting a pause, pause now
        if repeat_practice_loop.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            repeat_practice_loop.status = STARTED
        thisExp.nextEntry()
        
    # completed 99.0 repeats of 'repeat_practice_loop'
    repeat_practice_loop.status = FINISHED
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    # set up handler to look after randomisation of conditions etc
    SAM_instr_trials = data.TrialHandler2(
        name='SAM_instr_trials',
        nReps=1.0, 
        method='sequential', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=data.importConditions('SAM_loop.xlsx'), 
        seed=None, 
    )
    thisExp.addLoop(SAM_instr_trials)  # add the loop to the experiment
    thisSAM_instr_trial = SAM_instr_trials.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisSAM_instr_trial.rgb)
    if thisSAM_instr_trial != None:
        for paramName in thisSAM_instr_trial:
            globals()[paramName] = thisSAM_instr_trial[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisSAM_instr_trial in SAM_instr_trials:
        SAM_instr_trials.status = STARTED
        if hasattr(thisSAM_instr_trial, 'status'):
            thisSAM_instr_trial.status = STARTED
        currentLoop = SAM_instr_trials
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisSAM_instr_trial.rgb)
        if thisSAM_instr_trial != None:
            for paramName in thisSAM_instr_trial:
                globals()[paramName] = thisSAM_instr_trial[paramName]
        
        # --- Prepare to start Routine "SAM_instr_loop" ---
        # create an object to store info about Routine SAM_instr_loop
        SAM_instr_loop = data.Routine(
            name='SAM_instr_loop',
            components=[SAM_slides, SAM_instr_loop_mouse],
        )
        SAM_instr_loop.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        SAM_slides.setImage(Slide)
        # setup some python lists for storing info about the SAM_instr_loop_mouse
        SAM_instr_loop_mouse.x = []
        SAM_instr_loop_mouse.y = []
        SAM_instr_loop_mouse.leftButton = []
        SAM_instr_loop_mouse.midButton = []
        SAM_instr_loop_mouse.rightButton = []
        SAM_instr_loop_mouse.time = []
        gotValidClick = False  # until a click is received
        # store start times for SAM_instr_loop
        SAM_instr_loop.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        SAM_instr_loop.tStart = globalClock.getTime(format='float')
        SAM_instr_loop.status = STARTED
        thisExp.addData('SAM_instr_loop.started', SAM_instr_loop.tStart)
        SAM_instr_loop.maxDuration = None
        # keep track of which components have finished
        SAM_instr_loopComponents = SAM_instr_loop.components
        for thisComponent in SAM_instr_loop.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "SAM_instr_loop" ---
        SAM_instr_loop.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisSAM_instr_trial, 'status') and thisSAM_instr_trial.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *SAM_slides* updates
            
            # if SAM_slides is starting this frame...
            if SAM_slides.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                SAM_slides.frameNStart = frameN  # exact frame index
                SAM_slides.tStart = t  # local t and not account for scr refresh
                SAM_slides.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(SAM_slides, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'SAM_slides.started')
                # update status
                SAM_slides.status = STARTED
                SAM_slides.setAutoDraw(True)
            
            # if SAM_slides is active this frame...
            if SAM_slides.status == STARTED:
                # update params
                pass
            # *SAM_instr_loop_mouse* updates
            
            # if SAM_instr_loop_mouse is starting this frame...
            if SAM_instr_loop_mouse.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                SAM_instr_loop_mouse.frameNStart = frameN  # exact frame index
                SAM_instr_loop_mouse.tStart = t  # local t and not account for scr refresh
                SAM_instr_loop_mouse.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(SAM_instr_loop_mouse, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.addData('SAM_instr_loop_mouse.started', t)
                # update status
                SAM_instr_loop_mouse.status = STARTED
                SAM_instr_loop_mouse.mouseClock.reset()
                prevButtonState = SAM_instr_loop_mouse.getPressed()  # if button is down already this ISN'T a new click
            if SAM_instr_loop_mouse.status == STARTED:  # only update if started and not finished!
                buttons = SAM_instr_loop_mouse.getPressed()
                if buttons != prevButtonState:  # button state changed?
                    prevButtonState = buttons
                    if sum(buttons) > 0:  # state changed to a new click
                        pass
                        x, y = SAM_instr_loop_mouse.getPos()
                        SAM_instr_loop_mouse.x.append(x)
                        SAM_instr_loop_mouse.y.append(y)
                        buttons = SAM_instr_loop_mouse.getPressed()
                        SAM_instr_loop_mouse.leftButton.append(buttons[0])
                        SAM_instr_loop_mouse.midButton.append(buttons[1])
                        SAM_instr_loop_mouse.rightButton.append(buttons[2])
                        SAM_instr_loop_mouse.time.append(SAM_instr_loop_mouse.mouseClock.getTime())
                        
                        continueRoutine = False  # end routine on response
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=SAM_instr_loop,
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                SAM_instr_loop.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in SAM_instr_loop.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "SAM_instr_loop" ---
        for thisComponent in SAM_instr_loop.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for SAM_instr_loop
        SAM_instr_loop.tStop = globalClock.getTime(format='float')
        SAM_instr_loop.tStopRefresh = tThisFlipGlobal
        thisExp.addData('SAM_instr_loop.stopped', SAM_instr_loop.tStop)
        # store data for SAM_instr_trials (TrialHandler)
        SAM_instr_trials.addData('SAM_instr_loop_mouse.x', SAM_instr_loop_mouse.x)
        SAM_instr_trials.addData('SAM_instr_loop_mouse.y', SAM_instr_loop_mouse.y)
        SAM_instr_trials.addData('SAM_instr_loop_mouse.leftButton', SAM_instr_loop_mouse.leftButton)
        SAM_instr_trials.addData('SAM_instr_loop_mouse.midButton', SAM_instr_loop_mouse.midButton)
        SAM_instr_trials.addData('SAM_instr_loop_mouse.rightButton', SAM_instr_loop_mouse.rightButton)
        SAM_instr_trials.addData('SAM_instr_loop_mouse.time', SAM_instr_loop_mouse.time)
        # the Routine "SAM_instr_loop" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        # mark thisSAM_instr_trial as finished
        if hasattr(thisSAM_instr_trial, 'status'):
            thisSAM_instr_trial.status = FINISHED
        # if awaiting a pause, pause now
        if SAM_instr_trials.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            SAM_instr_trials.status = STARTED
        thisExp.nextEntry()
        
    # completed 1.0 repeats of 'SAM_instr_trials'
    SAM_instr_trials.status = FINISHED
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    # --- Prepare to start Routine "SAM_1" ---
    # create an object to store info about Routine SAM_1
    SAM_1 = data.Routine(
        name='SAM_1',
        components=[text_1_SAM_2, ValenceImg_2, text_valence_2, slider_valence, text_arousal, slider_arousal_1, SAM1_mouse_2, text_continue_2, arousal_image],
    )
    SAM_1.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    slider_valence.reset()
    slider_arousal_1.reset()
    # setup some python lists for storing info about the SAM1_mouse_2
    SAM1_mouse_2.x = []
    SAM1_mouse_2.y = []
    SAM1_mouse_2.leftButton = []
    SAM1_mouse_2.midButton = []
    SAM1_mouse_2.rightButton = []
    SAM1_mouse_2.time = []
    SAM1_mouse_2.clicked_name = []
    gotValidClick = False  # until a click is received
    # store start times for SAM_1
    SAM_1.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    SAM_1.tStart = globalClock.getTime(format='float')
    SAM_1.status = STARTED
    thisExp.addData('SAM_1.started', SAM_1.tStart)
    SAM_1.maxDuration = None
    # keep track of which components have finished
    SAM_1Components = SAM_1.components
    for thisComponent in SAM_1.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "SAM_1" ---
    SAM_1.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text_1_SAM_2* updates
        
        # if text_1_SAM_2 is starting this frame...
        if text_1_SAM_2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_1_SAM_2.frameNStart = frameN  # exact frame index
            text_1_SAM_2.tStart = t  # local t and not account for scr refresh
            text_1_SAM_2.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_1_SAM_2, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_1_SAM_2.started')
            # update status
            text_1_SAM_2.status = STARTED
            text_1_SAM_2.setAutoDraw(True)
        
        # if text_1_SAM_2 is active this frame...
        if text_1_SAM_2.status == STARTED:
            # update params
            pass
        
        # *ValenceImg_2* updates
        
        # if ValenceImg_2 is starting this frame...
        if ValenceImg_2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            ValenceImg_2.frameNStart = frameN  # exact frame index
            ValenceImg_2.tStart = t  # local t and not account for scr refresh
            ValenceImg_2.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(ValenceImg_2, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'ValenceImg_2.started')
            # update status
            ValenceImg_2.status = STARTED
            ValenceImg_2.setAutoDraw(True)
        
        # if ValenceImg_2 is active this frame...
        if ValenceImg_2.status == STARTED:
            # update params
            pass
        
        # *text_valence_2* updates
        
        # if text_valence_2 is starting this frame...
        if text_valence_2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_valence_2.frameNStart = frameN  # exact frame index
            text_valence_2.tStart = t  # local t and not account for scr refresh
            text_valence_2.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_valence_2, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_valence_2.started')
            # update status
            text_valence_2.status = STARTED
            text_valence_2.setAutoDraw(True)
        
        # if text_valence_2 is active this frame...
        if text_valence_2.status == STARTED:
            # update params
            pass
        
        # *slider_valence* updates
        
        # if slider_valence is starting this frame...
        if slider_valence.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            slider_valence.frameNStart = frameN  # exact frame index
            slider_valence.tStart = t  # local t and not account for scr refresh
            slider_valence.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(slider_valence, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'slider_valence.started')
            # update status
            slider_valence.status = STARTED
            slider_valence.setAutoDraw(True)
        
        # if slider_valence is active this frame...
        if slider_valence.status == STARTED:
            # update params
            pass
        
        # *text_arousal* updates
        
        # if text_arousal is starting this frame...
        if text_arousal.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_arousal.frameNStart = frameN  # exact frame index
            text_arousal.tStart = t  # local t and not account for scr refresh
            text_arousal.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_arousal, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_arousal.started')
            # update status
            text_arousal.status = STARTED
            text_arousal.setAutoDraw(True)
        
        # if text_arousal is active this frame...
        if text_arousal.status == STARTED:
            # update params
            pass
        
        # *slider_arousal_1* updates
        
        # if slider_arousal_1 is starting this frame...
        if slider_arousal_1.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            slider_arousal_1.frameNStart = frameN  # exact frame index
            slider_arousal_1.tStart = t  # local t and not account for scr refresh
            slider_arousal_1.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(slider_arousal_1, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'slider_arousal_1.started')
            # update status
            slider_arousal_1.status = STARTED
            slider_arousal_1.setAutoDraw(True)
        
        # if slider_arousal_1 is active this frame...
        if slider_arousal_1.status == STARTED:
            # update params
            pass
        # *SAM1_mouse_2* updates
        
        # if SAM1_mouse_2 is starting this frame...
        if SAM1_mouse_2.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            SAM1_mouse_2.frameNStart = frameN  # exact frame index
            SAM1_mouse_2.tStart = t  # local t and not account for scr refresh
            SAM1_mouse_2.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(SAM1_mouse_2, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.addData('SAM1_mouse_2.started', t)
            # update status
            SAM1_mouse_2.status = STARTED
            SAM1_mouse_2.mouseClock.reset()
            prevButtonState = SAM1_mouse_2.getPressed()  # if button is down already this ISN'T a new click
        if SAM1_mouse_2.status == STARTED:  # only update if started and not finished!
            buttons = SAM1_mouse_2.getPressed()
            if buttons != prevButtonState:  # button state changed?
                prevButtonState = buttons
                if sum(buttons) > 0:  # state changed to a new click
                    # check if the mouse was inside our 'clickable' objects
                    gotValidClick = False
                    clickableList = environmenttools.getFromNames(text_continue_2, namespace=locals())
                    for obj in clickableList:
                        # is this object clicked on?
                        if obj.contains(SAM1_mouse_2):
                            gotValidClick = True
                            SAM1_mouse_2.clicked_name.append(obj.name)
                    if not gotValidClick:
                        SAM1_mouse_2.clicked_name.append(None)
                    x, y = SAM1_mouse_2.getPos()
                    SAM1_mouse_2.x.append(x)
                    SAM1_mouse_2.y.append(y)
                    buttons = SAM1_mouse_2.getPressed()
                    SAM1_mouse_2.leftButton.append(buttons[0])
                    SAM1_mouse_2.midButton.append(buttons[1])
                    SAM1_mouse_2.rightButton.append(buttons[2])
                    SAM1_mouse_2.time.append(SAM1_mouse_2.mouseClock.getTime())
        
        # *text_continue_2* updates
        
        # if text_continue_2 is starting this frame...
        if text_continue_2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_continue_2.frameNStart = frameN  # exact frame index
            text_continue_2.tStart = t  # local t and not account for scr refresh
            text_continue_2.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_continue_2, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_continue_2.started')
            # update status
            text_continue_2.status = STARTED
            text_continue_2.setAutoDraw(True)
        
        # if text_continue_2 is active this frame...
        if text_continue_2.status == STARTED:
            # update params
            pass
        
        # *arousal_image* updates
        
        # if arousal_image is starting this frame...
        if arousal_image.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            arousal_image.frameNStart = frameN  # exact frame index
            arousal_image.tStart = t  # local t and not account for scr refresh
            arousal_image.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(arousal_image, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'arousal_image.started')
            # update status
            arousal_image.status = STARTED
            arousal_image.setAutoDraw(True)
        
        # if arousal_image is active this frame...
        if arousal_image.status == STARTED:
            # update params
            pass
        # Run 'Each Frame' code from code_9
        # In the "Each Frame" tab, check if responses are made
        if responded_slider_valence and responded_mouse_valence and responded_slider_arousal and responded_mouse_arousal:
            continueRoutine = False  # This will force the routine to end if both responses are given
        
        # Check response for Question 1
        if slider_valence.getRating() and not responded_slider_valence:
            responded_slider_valence = True  # Mark that Question 1 has been answered
        
        # Check response for Question 2
        if gotValidClick and not responded_mouse_valence:
            responded_mouse_valence = True # Mark that Question 2 has been answered
            
        # Check response for Question 1
        if slider_arousal_1.getRating() and not responded_slider_arousal:
            responded_slider_arousal = True  # Mark that Question 1 has been answered
        
        # Check response for Question 2
        if gotValidClick and not responded_mouse_arousal:
            responded_mouse_arousal = True # Mark that Question 2 has been answered
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=SAM_1,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            SAM_1.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in SAM_1.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "SAM_1" ---
    for thisComponent in SAM_1.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for SAM_1
    SAM_1.tStop = globalClock.getTime(format='float')
    SAM_1.tStopRefresh = tThisFlipGlobal
    thisExp.addData('SAM_1.stopped', SAM_1.tStop)
    thisExp.addData('slider_valence.response', slider_valence.getRating())
    thisExp.addData('slider_valence.rt', slider_valence.getRT())
    thisExp.addData('slider_arousal_1.response', slider_arousal_1.getRating())
    thisExp.addData('slider_arousal_1.rt', slider_arousal_1.getRT())
    # store data for thisExp (ExperimentHandler)
    thisExp.addData('SAM1_mouse_2.x', SAM1_mouse_2.x)
    thisExp.addData('SAM1_mouse_2.y', SAM1_mouse_2.y)
    thisExp.addData('SAM1_mouse_2.leftButton', SAM1_mouse_2.leftButton)
    thisExp.addData('SAM1_mouse_2.midButton', SAM1_mouse_2.midButton)
    thisExp.addData('SAM1_mouse_2.rightButton', SAM1_mouse_2.rightButton)
    thisExp.addData('SAM1_mouse_2.time', SAM1_mouse_2.time)
    thisExp.addData('SAM1_mouse_2.clicked_name', SAM1_mouse_2.clicked_name)
    # Run 'End Routine' code from code_9
    responded_slider_valence = False
    responded_mouse_valence = False#
    
    responded_slider_arousal = False
    responded_mouse_arousal= False#
    thisExp.nextEntry()
    # the Routine "SAM_1" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "repeat_instruction" ---
    # create an object to store info about Routine repeat_instruction
    repeat_instruction = data.Routine(
        name='repeat_instruction',
        components=[rep_instr_text, repeat_instr_mouse],
    )
    repeat_instruction.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # setup some python lists for storing info about the repeat_instr_mouse
    repeat_instr_mouse.x = []
    repeat_instr_mouse.y = []
    repeat_instr_mouse.leftButton = []
    repeat_instr_mouse.midButton = []
    repeat_instr_mouse.rightButton = []
    repeat_instr_mouse.time = []
    repeat_instr_mouse.clicked_name = []
    gotValidClick = False  # until a click is received
    # store start times for repeat_instruction
    repeat_instruction.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    repeat_instruction.tStart = globalClock.getTime(format='float')
    repeat_instruction.status = STARTED
    thisExp.addData('repeat_instruction.started', repeat_instruction.tStart)
    repeat_instruction.maxDuration = None
    # keep track of which components have finished
    repeat_instructionComponents = repeat_instruction.components
    for thisComponent in repeat_instruction.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "repeat_instruction" ---
    repeat_instruction.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *rep_instr_text* updates
        
        # if rep_instr_text is starting this frame...
        if rep_instr_text.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            rep_instr_text.frameNStart = frameN  # exact frame index
            rep_instr_text.tStart = t  # local t and not account for scr refresh
            rep_instr_text.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(rep_instr_text, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'rep_instr_text.started')
            # update status
            rep_instr_text.status = STARTED
            rep_instr_text.setAutoDraw(True)
        
        # if rep_instr_text is active this frame...
        if rep_instr_text.status == STARTED:
            # update params
            pass
        # *repeat_instr_mouse* updates
        
        # if repeat_instr_mouse is starting this frame...
        if repeat_instr_mouse.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            repeat_instr_mouse.frameNStart = frameN  # exact frame index
            repeat_instr_mouse.tStart = t  # local t and not account for scr refresh
            repeat_instr_mouse.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(repeat_instr_mouse, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.addData('repeat_instr_mouse.started', t)
            # update status
            repeat_instr_mouse.status = STARTED
            repeat_instr_mouse.mouseClock.reset()
            prevButtonState = repeat_instr_mouse.getPressed()  # if button is down already this ISN'T a new click
        if repeat_instr_mouse.status == STARTED:  # only update if started and not finished!
            buttons = repeat_instr_mouse.getPressed()
            if buttons != prevButtonState:  # button state changed?
                prevButtonState = buttons
                if sum(buttons) > 0:  # state changed to a new click
                    # check if the mouse was inside our 'clickable' objects
                    gotValidClick = False
                    clickableList = environmenttools.getFromNames(rep_instr_text, namespace=locals())
                    for obj in clickableList:
                        # is this object clicked on?
                        if obj.contains(repeat_instr_mouse):
                            gotValidClick = True
                            repeat_instr_mouse.clicked_name.append(obj.name)
                    if not gotValidClick:
                        repeat_instr_mouse.clicked_name.append(None)
                    x, y = repeat_instr_mouse.getPos()
                    repeat_instr_mouse.x.append(x)
                    repeat_instr_mouse.y.append(y)
                    buttons = repeat_instr_mouse.getPressed()
                    repeat_instr_mouse.leftButton.append(buttons[0])
                    repeat_instr_mouse.midButton.append(buttons[1])
                    repeat_instr_mouse.rightButton.append(buttons[2])
                    repeat_instr_mouse.time.append(repeat_instr_mouse.mouseClock.getTime())
                    if gotValidClick:
                        continueRoutine = False  # end routine on response
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=repeat_instruction,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            repeat_instruction.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in repeat_instruction.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "repeat_instruction" ---
    for thisComponent in repeat_instruction.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for repeat_instruction
    repeat_instruction.tStop = globalClock.getTime(format='float')
    repeat_instruction.tStopRefresh = tThisFlipGlobal
    thisExp.addData('repeat_instruction.stopped', repeat_instruction.tStop)
    # store data for thisExp (ExperimentHandler)
    thisExp.addData('repeat_instr_mouse.x', repeat_instr_mouse.x)
    thisExp.addData('repeat_instr_mouse.y', repeat_instr_mouse.y)
    thisExp.addData('repeat_instr_mouse.leftButton', repeat_instr_mouse.leftButton)
    thisExp.addData('repeat_instr_mouse.midButton', repeat_instr_mouse.midButton)
    thisExp.addData('repeat_instr_mouse.rightButton', repeat_instr_mouse.rightButton)
    thisExp.addData('repeat_instr_mouse.time', repeat_instr_mouse.time)
    thisExp.addData('repeat_instr_mouse.clicked_name', repeat_instr_mouse.clicked_name)
    thisExp.nextEntry()
    # the Routine "repeat_instruction" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "pre_start" ---
    # create an object to store info about Routine pre_start
    pre_start = data.Routine(
        name='pre_start',
        components=[pre_start_text],
    )
    pre_start.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # store start times for pre_start
    pre_start.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    pre_start.tStart = globalClock.getTime(format='float')
    pre_start.status = STARTED
    thisExp.addData('pre_start.started', pre_start.tStart)
    pre_start.maxDuration = None
    # keep track of which components have finished
    pre_startComponents = pre_start.components
    for thisComponent in pre_start.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "pre_start" ---
    pre_start.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine and routineTimer.getTime() < 2.5:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *pre_start_text* updates
        
        # if pre_start_text is starting this frame...
        if pre_start_text.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            pre_start_text.frameNStart = frameN  # exact frame index
            pre_start_text.tStart = t  # local t and not account for scr refresh
            pre_start_text.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(pre_start_text, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'pre_start_text.started')
            # update status
            pre_start_text.status = STARTED
            pre_start_text.setAutoDraw(True)
        
        # if pre_start_text is active this frame...
        if pre_start_text.status == STARTED:
            # update params
            pass
        
        # if pre_start_text is stopping this frame...
        if pre_start_text.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > pre_start_text.tStartRefresh + 2.5-frameTolerance:
                # keep track of stop time/frame for later
                pre_start_text.tStop = t  # not accounting for scr refresh
                pre_start_text.tStopRefresh = tThisFlipGlobal  # on global time
                pre_start_text.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'pre_start_text.stopped')
                # update status
                pre_start_text.status = FINISHED
                pre_start_text.setAutoDraw(False)
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=pre_start,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            pre_start.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in pre_start.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "pre_start" ---
    for thisComponent in pre_start.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for pre_start
    pre_start.tStop = globalClock.getTime(format='float')
    pre_start.tStopRefresh = tThisFlipGlobal
    thisExp.addData('pre_start.stopped', pre_start.tStop)
    # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
    if pre_start.maxDurationReached:
        routineTimer.addTime(-pre_start.maxDuration)
    elif pre_start.forceEnded:
        routineTimer.reset()
    else:
        routineTimer.addTime(-2.500000)
    thisExp.nextEntry()
    
    # set up handler to look after randomisation of conditions etc
    block_loop = data.TrialHandler2(
        name='block_loop',
        nReps=1.0, 
        method='sequential', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=data.importConditions(stimuli_list), 
        seed=None, 
    )
    thisExp.addLoop(block_loop)  # add the loop to the experiment
    thisBlock_loop = block_loop.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisBlock_loop.rgb)
    if thisBlock_loop != None:
        for paramName in thisBlock_loop:
            globals()[paramName] = thisBlock_loop[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisBlock_loop in block_loop:
        block_loop.status = STARTED
        if hasattr(thisBlock_loop, 'status'):
            thisBlock_loop.status = STARTED
        currentLoop = block_loop
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisBlock_loop.rgb)
        if thisBlock_loop != None:
            for paramName in thisBlock_loop:
                globals()[paramName] = thisBlock_loop[paramName]
        
        # set up handler to look after randomisation of conditions etc
        syllable_loop = data.TrialHandler2(
            name='syllable_loop',
            nReps=1.0, 
            method='sequential', 
            extraInfo=expInfo, 
            originPath=-1, 
            trialList=data.importConditions(listers), 
            seed=None, 
        )
        thisExp.addLoop(syllable_loop)  # add the loop to the experiment
        thisSyllable_loop = syllable_loop.trialList[0]  # so we can initialise stimuli with some values
        # abbreviate parameter names if possible (e.g. rgb = thisSyllable_loop.rgb)
        if thisSyllable_loop != None:
            for paramName in thisSyllable_loop:
                globals()[paramName] = thisSyllable_loop[paramName]
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        
        for thisSyllable_loop in syllable_loop:
            syllable_loop.status = STARTED
            if hasattr(thisSyllable_loop, 'status'):
                thisSyllable_loop.status = STARTED
            currentLoop = syllable_loop
            thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
            if thisSession is not None:
                # if running in a Session with a Liaison client, send data up to now
                thisSession.sendExperimentData()
            # abbreviate parameter names if possible (e.g. rgb = thisSyllable_loop.rgb)
            if thisSyllable_loop != None:
                for paramName in thisSyllable_loop:
                    globals()[paramName] = thisSyllable_loop[paramName]
            
            # --- Prepare to start Routine "go_routine" ---
            # create an object to store info about Routine go_routine
            go_routine = data.Routine(
                name='go_routine',
                components=[],
            )
            go_routine.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            # Run 'Begin Routine' code from code_5
            
            
            
            # store start times for go_routine
            go_routine.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            go_routine.tStart = globalClock.getTime(format='float')
            go_routine.status = STARTED
            thisExp.addData('go_routine.started', go_routine.tStart)
            go_routine.maxDuration = None
            # keep track of which components have finished
            go_routineComponents = go_routine.components
            for thisComponent in go_routine.components:
                thisComponent.tStart = None
                thisComponent.tStop = None
                thisComponent.tStartRefresh = None
                thisComponent.tStopRefresh = None
                if hasattr(thisComponent, 'status'):
                    thisComponent.status = NOT_STARTED
            # reset timers
            t = 0
            _timeToFirstFrame = win.getFutureFlipTime(clock="now")
            frameN = -1
            
            # --- Run Routine "go_routine" ---
            go_routine.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine:
                # if trial has changed, end Routine now
                if hasattr(thisSyllable_loop, 'status') and thisSyllable_loop.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                # Run 'Each Frame' code from code_5
                if trialNumber == 0:
                   go_target = 1
                else:
                   go_target =0
                    
                
                # check for quit (typically the Esc key)
                if defaultKeyboard.getKeys(keyList=["escape"]):
                    thisExp.status = FINISHED
                if thisExp.status == FINISHED or endExpNow:
                    endExperiment(thisExp, win=win)
                    return
                # pause experiment here if requested
                if thisExp.status == PAUSED:
                    pauseExperiment(
                        thisExp=thisExp, 
                        win=win, 
                        timers=[routineTimer, globalClock], 
                        currentRoutine=go_routine,
                    )
                    # skip the frame we paused on
                    continue
                
                # check if all components have finished
                if not continueRoutine:  # a component has requested a forced-end of Routine
                    go_routine.forceEnded = routineForceEnded = True
                    break
                continueRoutine = False  # will revert to True if at least one component still running
                for thisComponent in go_routine.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "go_routine" ---
            for thisComponent in go_routine.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for go_routine
            go_routine.tStop = globalClock.getTime(format='float')
            go_routine.tStopRefresh = tThisFlipGlobal
            thisExp.addData('go_routine.stopped', go_routine.tStop)
            # the Routine "go_routine" was not non-slip safe, so reset the non-slip timer
            routineTimer.reset()
            
            # set up handler to look after randomisation of conditions etc
            trials = data.TrialHandler2(
                name='trials',
                nReps=go_target, 
                method='sequential', 
                extraInfo=expInfo, 
                originPath=-1, 
                trialList=[None], 
                seed=12345, 
            )
            thisExp.addLoop(trials)  # add the loop to the experiment
            thisTrial = trials.trialList[0]  # so we can initialise stimuli with some values
            # abbreviate parameter names if possible (e.g. rgb = thisTrial.rgb)
            if thisTrial != None:
                for paramName in thisTrial:
                    globals()[paramName] = thisTrial[paramName]
            if thisSession is not None:
                # if running in a Session with a Liaison client, send data up to now
                thisSession.sendExperimentData()
            
            for thisTrial in trials:
                trials.status = STARTED
                if hasattr(thisTrial, 'status'):
                    thisTrial.status = STARTED
                currentLoop = trials
                thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
                if thisSession is not None:
                    # if running in a Session with a Liaison client, send data up to now
                    thisSession.sendExperimentData()
                # abbreviate parameter names if possible (e.g. rgb = thisTrial.rgb)
                if thisTrial != None:
                    for paramName in thisTrial:
                        globals()[paramName] = thisTrial[paramName]
                
                # --- Prepare to start Routine "Target_info" ---
                # create an object to store info about Routine Target_info
                Target_info = data.Routine(
                    name='Target_info',
                    components=[text_2, target_wind, sound_target_info],
                )
                Target_info.status = NOT_STARTED
                continueRoutine = True
                # update component parameters for each repeat
                # Run 'Begin Routine' code from code_3
                
                # clear the events
                event.clearEvents()
                
                #f thisN != 0:
                #    continueRoutine = False  # This will stop the routine from continuing
                    
                c_target_path = target_syll_path +target+".mp3"
                
                # print(c_target_path)
                
                # print("target is" + target)
                text_2.setText('The target of this trial is\n\n\n')
                target_wind.setText(target)
                sound_target_info.setSound(c_target_path, secs=5, hamming=True)
                sound_target_info.setVolume(1.0, log=False)
                sound_target_info.seek(0)
                # store start times for Target_info
                Target_info.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
                Target_info.tStart = globalClock.getTime(format='float')
                Target_info.status = STARTED
                thisExp.addData('Target_info.started', Target_info.tStart)
                Target_info.maxDuration = None
                # keep track of which components have finished
                Target_infoComponents = Target_info.components
                for thisComponent in Target_info.components:
                    thisComponent.tStart = None
                    thisComponent.tStop = None
                    thisComponent.tStartRefresh = None
                    thisComponent.tStopRefresh = None
                    if hasattr(thisComponent, 'status'):
                        thisComponent.status = NOT_STARTED
                # reset timers
                t = 0
                _timeToFirstFrame = win.getFutureFlipTime(clock="now")
                frameN = -1
                
                # --- Run Routine "Target_info" ---
                Target_info.forceEnded = routineForceEnded = not continueRoutine
                while continueRoutine and routineTimer.getTime() < 6.0:
                    # if trial has changed, end Routine now
                    if hasattr(thisTrial, 'status') and thisTrial.status == STOPPING:
                        continueRoutine = False
                    # get current time
                    t = routineTimer.getTime()
                    tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                    tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                    frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                    # update/draw components on each frame
                    
                    # *text_2* updates
                    
                    # if text_2 is starting this frame...
                    if text_2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                        # keep track of start time/frame for later
                        text_2.frameNStart = frameN  # exact frame index
                        text_2.tStart = t  # local t and not account for scr refresh
                        text_2.tStartRefresh = tThisFlipGlobal  # on global time
                        win.timeOnFlip(text_2, 'tStartRefresh')  # time at next scr refresh
                        # add timestamp to datafile
                        thisExp.timestampOnFlip(win, 'text_2.started')
                        # update status
                        text_2.status = STARTED
                        text_2.setAutoDraw(True)
                    
                    # if text_2 is active this frame...
                    if text_2.status == STARTED:
                        # update params
                        pass
                    
                    # if text_2 is stopping this frame...
                    if text_2.status == STARTED:
                        # is it time to stop? (based on global clock, using actual start)
                        if tThisFlipGlobal > text_2.tStartRefresh + 6-frameTolerance:
                            # keep track of stop time/frame for later
                            text_2.tStop = t  # not accounting for scr refresh
                            text_2.tStopRefresh = tThisFlipGlobal  # on global time
                            text_2.frameNStop = frameN  # exact frame index
                            # add timestamp to datafile
                            thisExp.timestampOnFlip(win, 'text_2.stopped')
                            # update status
                            text_2.status = FINISHED
                            text_2.setAutoDraw(False)
                    
                    # *target_wind* updates
                    
                    # if target_wind is starting this frame...
                    if target_wind.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                        # keep track of start time/frame for later
                        target_wind.frameNStart = frameN  # exact frame index
                        target_wind.tStart = t  # local t and not account for scr refresh
                        target_wind.tStartRefresh = tThisFlipGlobal  # on global time
                        win.timeOnFlip(target_wind, 'tStartRefresh')  # time at next scr refresh
                        # add timestamp to datafile
                        thisExp.timestampOnFlip(win, 'target_wind.started')
                        # update status
                        target_wind.status = STARTED
                        target_wind.setAutoDraw(True)
                    
                    # if target_wind is active this frame...
                    if target_wind.status == STARTED:
                        # update params
                        pass
                    
                    # if target_wind is stopping this frame...
                    if target_wind.status == STARTED:
                        # is it time to stop? (based on global clock, using actual start)
                        if tThisFlipGlobal > target_wind.tStartRefresh + 6-frameTolerance:
                            # keep track of stop time/frame for later
                            target_wind.tStop = t  # not accounting for scr refresh
                            target_wind.tStopRefresh = tThisFlipGlobal  # on global time
                            target_wind.frameNStop = frameN  # exact frame index
                            # add timestamp to datafile
                            thisExp.timestampOnFlip(win, 'target_wind.stopped')
                            # update status
                            target_wind.status = FINISHED
                            target_wind.setAutoDraw(False)
                    
                    # *sound_target_info* updates
                    
                    # if sound_target_info is starting this frame...
                    if sound_target_info.status == NOT_STARTED and tThisFlip >= 1-frameTolerance:
                        # keep track of start time/frame for later
                        sound_target_info.frameNStart = frameN  # exact frame index
                        sound_target_info.tStart = t  # local t and not account for scr refresh
                        sound_target_info.tStartRefresh = tThisFlipGlobal  # on global time
                        # add timestamp to datafile
                        thisExp.addData('sound_target_info.started', tThisFlipGlobal)
                        # update status
                        sound_target_info.status = STARTED
                        sound_target_info.play(when=win)  # sync with win flip
                    
                    # if sound_target_info is stopping this frame...
                    if sound_target_info.status == STARTED:
                        # is it time to stop? (based on global clock, using actual start)
                        if tThisFlipGlobal > sound_target_info.tStartRefresh + 5-frameTolerance or sound_target_info.isFinished:
                            # keep track of stop time/frame for later
                            sound_target_info.tStop = t  # not accounting for scr refresh
                            sound_target_info.tStopRefresh = tThisFlipGlobal  # on global time
                            sound_target_info.frameNStop = frameN  # exact frame index
                            # add timestamp to datafile
                            thisExp.timestampOnFlip(win, 'sound_target_info.stopped')
                            # update status
                            sound_target_info.status = FINISHED
                            sound_target_info.stop()
                    
                    # check for quit (typically the Esc key)
                    if defaultKeyboard.getKeys(keyList=["escape"]):
                        thisExp.status = FINISHED
                    if thisExp.status == FINISHED or endExpNow:
                        endExperiment(thisExp, win=win)
                        return
                    # pause experiment here if requested
                    if thisExp.status == PAUSED:
                        pauseExperiment(
                            thisExp=thisExp, 
                            win=win, 
                            timers=[routineTimer, globalClock], 
                            currentRoutine=Target_info,
                        )
                        # skip the frame we paused on
                        continue
                    
                    # check if all components have finished
                    if not continueRoutine:  # a component has requested a forced-end of Routine
                        Target_info.forceEnded = routineForceEnded = True
                        break
                    continueRoutine = False  # will revert to True if at least one component still running
                    for thisComponent in Target_info.components:
                        if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                            continueRoutine = True
                            break  # at least one component has not yet finished
                    
                    # refresh the screen
                    if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                        win.flip()
                
                # --- Ending Routine "Target_info" ---
                for thisComponent in Target_info.components:
                    if hasattr(thisComponent, "setAutoDraw"):
                        thisComponent.setAutoDraw(False)
                # store stop times for Target_info
                Target_info.tStop = globalClock.getTime(format='float')
                Target_info.tStopRefresh = tThisFlipGlobal
                thisExp.addData('Target_info.stopped', Target_info.tStop)
                # Run 'End Routine' code from code_3
                trialNumber = trialNumber+1
                sound_target_info.pause()  # ensure sound has stopped at end of Routine
                # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
                if Target_info.maxDurationReached:
                    routineTimer.addTime(-Target_info.maxDuration)
                elif Target_info.forceEnded:
                    routineTimer.reset()
                else:
                    routineTimer.addTime(-6.000000)
                # mark thisTrial as finished
                if hasattr(thisTrial, 'status'):
                    thisTrial.status = FINISHED
                # if awaiting a pause, pause now
                if trials.status == PAUSED:
                    thisExp.status = PAUSED
                    pauseExperiment(
                        thisExp=thisExp, 
                        win=win, 
                        timers=[globalClock], 
                    )
                    # once done pausing, restore running status
                    trials.status = STARTED
                thisExp.nextEntry()
                
            # completed go_target repeats of 'trials'
            trials.status = FINISHED
            
            if thisSession is not None:
                # if running in a Session with a Liaison client, send data up to now
                thisSession.sendExperimentData()
            
            # --- Prepare to start Routine "Trial" ---
            # create an object to store info about Routine Trial
            Trial = data.Routine(
                name='Trial',
                components=[Syllable, key_resp, target_syll, feedb_image],
            )
            Trial.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            Syllable.setSound(syllable_path, secs=21, hamming=True)
            Syllable.setVolume(1.0, log=False)
            Syllable.seek(0)
            # create starting attributes for key_resp
            key_resp.keys = []
            key_resp.rt = []
            _key_resp_allKeys = []
            target_syll.setText(target)
            # Run 'Begin Routine' code from code_6
            # set up the accuracy to None
            #accuracy = None
            
            
            # if the syllable is the target, reset the clock
            if is_target == 1:
                is_recording=True # record the key presses for accuracy
                TargetClock.reset() # start the clock
                target_pos = syllable_pos # repeat the position of the target
                target_rep = repetition # repeat the repetition of the word of the target
                
            feedb_image.setImage('empty.png')
            # store start times for Trial
            Trial.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            Trial.tStart = globalClock.getTime(format='float')
            Trial.status = STARTED
            thisExp.addData('Trial.started', Trial.tStart)
            Trial.maxDuration = 0.35
            # keep track of which components have finished
            TrialComponents = Trial.components
            for thisComponent in Trial.components:
                thisComponent.tStart = None
                thisComponent.tStop = None
                thisComponent.tStartRefresh = None
                thisComponent.tStopRefresh = None
                if hasattr(thisComponent, 'status'):
                    thisComponent.status = NOT_STARTED
            # reset timers
            t = 0
            _timeToFirstFrame = win.getFutureFlipTime(clock="now")
            frameN = -1
            
            # --- Run Routine "Trial" ---
            Trial.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine:
                # if trial has changed, end Routine now
                if hasattr(thisSyllable_loop, 'status') and thisSyllable_loop.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                # is it time to end the Routine? (based on local clock)
                if tThisFlip > Trial.maxDuration-frameTolerance:
                    Trial.maxDurationReached = True
                    continueRoutine = False
                
                # *Syllable* updates
                
                # if Syllable is starting this frame...
                if Syllable.status == NOT_STARTED and frameN >= 3:
                    # keep track of start time/frame for later
                    Syllable.frameNStart = frameN  # exact frame index
                    Syllable.tStart = t  # local t and not account for scr refresh
                    Syllable.tStartRefresh = tThisFlipGlobal  # on global time
                    # add timestamp to datafile
                    thisExp.addData('Syllable.started', tThisFlipGlobal)
                    # update status
                    Syllable.status = STARTED
                    Syllable.play(when=win)  # sync with win flip
                
                # if Syllable is stopping this frame...
                if Syllable.status == STARTED:
                    if frameN >= (Syllable.frameNStart + 21) or Syllable.isFinished:
                        # keep track of stop time/frame for later
                        Syllable.tStop = t  # not accounting for scr refresh
                        Syllable.tStopRefresh = tThisFlipGlobal  # on global time
                        Syllable.frameNStop = frameN  # exact frame index
                        # add timestamp to datafile
                        thisExp.timestampOnFlip(win, 'Syllable.stopped')
                        # update status
                        Syllable.status = FINISHED
                        Syllable.stop()
                
                # *key_resp* updates
                waitOnFlip = False
                
                # if key_resp is starting this frame...
                if key_resp.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                    # keep track of start time/frame for later
                    key_resp.frameNStart = frameN  # exact frame index
                    key_resp.tStart = t  # local t and not account for scr refresh
                    key_resp.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(key_resp, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'key_resp.started')
                    # update status
                    key_resp.status = STARTED
                    # keyboard checking is just starting
                    waitOnFlip = True
                    win.callOnFlip(key_resp.clock.reset)  # t=0 on next screen flip
                    win.callOnFlip(key_resp.clearEvents, eventType='keyboard')  # clear events on next screen flip
                if key_resp.status == STARTED and not waitOnFlip:
                    theseKeys = key_resp.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
                    _key_resp_allKeys.extend(theseKeys)
                    if len(_key_resp_allKeys):
                        key_resp.keys = [key.name for key in _key_resp_allKeys]  # storing all keys
                        key_resp.rt = [key.rt for key in _key_resp_allKeys]
                        key_resp.duration = [key.duration for key in _key_resp_allKeys]
                
                # *target_syll* updates
                
                # if target_syll is starting this frame...
                if target_syll.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    target_syll.frameNStart = frameN  # exact frame index
                    target_syll.tStart = t  # local t and not account for scr refresh
                    target_syll.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(target_syll, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'target_syll.started')
                    # update status
                    target_syll.status = STARTED
                    target_syll.setAutoDraw(True)
                
                # if target_syll is active this frame...
                if target_syll.status == STARTED:
                    # update params
                    pass
                # Run 'Each Frame' code from code_6
                if show_image == False:
                   feedb_image.setAutoDraw(False)
                
                # Get key presses for the spacebar, with timestamps based on TargetClock
                
                if is_recording==True:
                 #accuracy = 0
                 keys = event.getKeys(keyList=['space'])
                 if keys:
                      RT = TargetClock.getTime()
                      thisExp.addData('RTms', RT*1000)
                      is_recording=False # stop recording until the next key press
                      ImageTimerClock.reset() # for rthe presentation of feedbac
                      show_image = True
                      if RT*1000 > 1200:
                        accuracy = 0
                        feedb_image.setImage(neg_feedback)  # Show your image
                        #feedb_image.setAutoDraw(True)  # Hide the image at the start
                        thisExp.addData('accuracy', accuracy)
                        resp_corr.append(accuracy) # append accuracy
                      elif RT*1000 <= 1200:
                        accuracy = 1
                        feedb_image.setImage(pos_feedback)  # Show your imagec
                        #feedb_image.setAutoDraw(True)
                        thisExp.addData('accuracy', accuracy)
                        resp_corr.append(accuracy) # append accuracy
                      feedb_image.setAutoDraw(True)
                 elif TargetClock.getTime()*1000> 1200:
                     accuracy = 0
                     is_recording=False 
                     feedb_image.setImage(neg_feedback)  # Show your image
                     feedb_image.setAutoDraw(True)  # Hide the image at the start
                     ImageTimerClock.reset() # for rthe presentation of feedbac
                     show_image = True
                     thisExp.addData('accuracy', accuracy)
                     resp_corr.append(accuracy) # append accuracy
                 event.clearEvents()
                 
                else:
                   keys = event.getKeys(keyList=['space'])
                   accuracy = 0
                   if keys:
                    ImageTimerClock.reset()
                    show_image = True
                    #feedb_image = "thumb_down.png"
                    feedb_image.setImage(neg_feedback)  # Show your image
                    feedb_image.setAutoDraw(True)
                    event.clearEvents() 
                     
                
                
                # add the time to the timer of the image
                if show_image == True:
                 time_image = ImageTimerClock.getTime()*1000 # for rthe presentation of feedbac
                 if time_image>= 500:
                   feedb_image.setAutoDraw(False)  # Hide the image at the start
                   show_image= False
                   ImageTimerClock.reset() # start the clock
                
                
                
                
                
                # *feedb_image* updates
                
                # if feedb_image is starting this frame...
                if feedb_image.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    feedb_image.frameNStart = frameN  # exact frame index
                    feedb_image.tStart = t  # local t and not account for scr refresh
                    feedb_image.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(feedb_image, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'feedb_image.started')
                    # update status
                    feedb_image.status = STARTED
                    feedb_image.setAutoDraw(True)
                
                # if feedb_image is active this frame...
                if feedb_image.status == STARTED:
                    # update params
                    pass
                
                # check for quit (typically the Esc key)
                if defaultKeyboard.getKeys(keyList=["escape"]):
                    thisExp.status = FINISHED
                if thisExp.status == FINISHED or endExpNow:
                    endExperiment(thisExp, win=win)
                    return
                # pause experiment here if requested
                if thisExp.status == PAUSED:
                    pauseExperiment(
                        thisExp=thisExp, 
                        win=win, 
                        timers=[routineTimer, globalClock], 
                        currentRoutine=Trial,
                    )
                    # skip the frame we paused on
                    continue
                
                # check if all components have finished
                if not continueRoutine:  # a component has requested a forced-end of Routine
                    Trial.forceEnded = routineForceEnded = True
                    break
                continueRoutine = False  # will revert to True if at least one component still running
                for thisComponent in Trial.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "Trial" ---
            for thisComponent in Trial.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for Trial
            Trial.tStop = globalClock.getTime(format='float')
            Trial.tStopRefresh = tThisFlipGlobal
            thisExp.addData('Trial.stopped', Trial.tStop)
            # check responses
            if key_resp.keys in ['', [], None]:  # No response was made
                key_resp.keys = None
            syllable_loop.addData('key_resp.keys',key_resp.keys)
            if key_resp.keys != None:  # we had a response
                syllable_loop.addData('key_resp.rt', key_resp.rt)
                syllable_loop.addData('key_resp.duration', key_resp.duration)
            # Run 'End Routine' code from code_6
            trialNumber = trialNumber+1;
            
            # show feedback
            print(accuracy)
            
                 
            
            
            thisExp.addData('target_pos', target_pos)
            thisExp.addData('target_rep', target_rep)
            
            # append the correct response
            
            
            
            
            # the Routine "Trial" was not non-slip safe, so reset the non-slip timer
            routineTimer.reset()
            # mark thisSyllable_loop as finished
            if hasattr(thisSyllable_loop, 'status'):
                thisSyllable_loop.status = FINISHED
            # if awaiting a pause, pause now
            if syllable_loop.status == PAUSED:
                thisExp.status = PAUSED
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[globalClock], 
                )
                # once done pausing, restore running status
                syllable_loop.status = STARTED
            thisExp.nextEntry()
            
        # completed 1.0 repeats of 'syllable_loop'
        syllable_loop.status = FINISHED
        
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        
        # --- Prepare to start Routine "SAM" ---
        # create an object to store info about Routine SAM
        SAM = data.Routine(
            name='SAM',
            components=[text_1_SAM_practice, ValenceImg_practice, text_valence_practice, slider_valence_2, text_arousal_practice, slider_arousal, SAM_mouse, text_continue_practice, arousal_image_practice],
        )
        SAM.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        slider_valence_2.reset()
        slider_arousal.reset()
        # setup some python lists for storing info about the SAM_mouse
        SAM_mouse.x = []
        SAM_mouse.y = []
        SAM_mouse.leftButton = []
        SAM_mouse.midButton = []
        SAM_mouse.rightButton = []
        SAM_mouse.time = []
        SAM_mouse.clicked_name = []
        gotValidClick = False  # until a click is received
        # store start times for SAM
        SAM.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        SAM.tStart = globalClock.getTime(format='float')
        SAM.status = STARTED
        thisExp.addData('SAM.started', SAM.tStart)
        SAM.maxDuration = None
        # keep track of which components have finished
        SAMComponents = SAM.components
        for thisComponent in SAM.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "SAM" ---
        SAM.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisBlock_loop, 'status') and thisBlock_loop.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *text_1_SAM_practice* updates
            
            # if text_1_SAM_practice is starting this frame...
            if text_1_SAM_practice.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_1_SAM_practice.frameNStart = frameN  # exact frame index
                text_1_SAM_practice.tStart = t  # local t and not account for scr refresh
                text_1_SAM_practice.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_1_SAM_practice, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_1_SAM_practice.started')
                # update status
                text_1_SAM_practice.status = STARTED
                text_1_SAM_practice.setAutoDraw(True)
            
            # if text_1_SAM_practice is active this frame...
            if text_1_SAM_practice.status == STARTED:
                # update params
                pass
            
            # *ValenceImg_practice* updates
            
            # if ValenceImg_practice is starting this frame...
            if ValenceImg_practice.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                ValenceImg_practice.frameNStart = frameN  # exact frame index
                ValenceImg_practice.tStart = t  # local t and not account for scr refresh
                ValenceImg_practice.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(ValenceImg_practice, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'ValenceImg_practice.started')
                # update status
                ValenceImg_practice.status = STARTED
                ValenceImg_practice.setAutoDraw(True)
            
            # if ValenceImg_practice is active this frame...
            if ValenceImg_practice.status == STARTED:
                # update params
                pass
            
            # *text_valence_practice* updates
            
            # if text_valence_practice is starting this frame...
            if text_valence_practice.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_valence_practice.frameNStart = frameN  # exact frame index
                text_valence_practice.tStart = t  # local t and not account for scr refresh
                text_valence_practice.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_valence_practice, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_valence_practice.started')
                # update status
                text_valence_practice.status = STARTED
                text_valence_practice.setAutoDraw(True)
            
            # if text_valence_practice is active this frame...
            if text_valence_practice.status == STARTED:
                # update params
                pass
            
            # *slider_valence_2* updates
            
            # if slider_valence_2 is starting this frame...
            if slider_valence_2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                slider_valence_2.frameNStart = frameN  # exact frame index
                slider_valence_2.tStart = t  # local t and not account for scr refresh
                slider_valence_2.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(slider_valence_2, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'slider_valence_2.started')
                # update status
                slider_valence_2.status = STARTED
                slider_valence_2.setAutoDraw(True)
            
            # if slider_valence_2 is active this frame...
            if slider_valence_2.status == STARTED:
                # update params
                pass
            
            # *text_arousal_practice* updates
            
            # if text_arousal_practice is starting this frame...
            if text_arousal_practice.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_arousal_practice.frameNStart = frameN  # exact frame index
                text_arousal_practice.tStart = t  # local t and not account for scr refresh
                text_arousal_practice.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_arousal_practice, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_arousal_practice.started')
                # update status
                text_arousal_practice.status = STARTED
                text_arousal_practice.setAutoDraw(True)
            
            # if text_arousal_practice is active this frame...
            if text_arousal_practice.status == STARTED:
                # update params
                pass
            
            # *slider_arousal* updates
            
            # if slider_arousal is starting this frame...
            if slider_arousal.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                slider_arousal.frameNStart = frameN  # exact frame index
                slider_arousal.tStart = t  # local t and not account for scr refresh
                slider_arousal.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(slider_arousal, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'slider_arousal.started')
                # update status
                slider_arousal.status = STARTED
                slider_arousal.setAutoDraw(True)
            
            # if slider_arousal is active this frame...
            if slider_arousal.status == STARTED:
                # update params
                pass
            # *SAM_mouse* updates
            
            # if SAM_mouse is starting this frame...
            if SAM_mouse.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                SAM_mouse.frameNStart = frameN  # exact frame index
                SAM_mouse.tStart = t  # local t and not account for scr refresh
                SAM_mouse.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(SAM_mouse, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.addData('SAM_mouse.started', t)
                # update status
                SAM_mouse.status = STARTED
                SAM_mouse.mouseClock.reset()
                prevButtonState = SAM_mouse.getPressed()  # if button is down already this ISN'T a new click
            if SAM_mouse.status == STARTED:  # only update if started and not finished!
                buttons = SAM_mouse.getPressed()
                if buttons != prevButtonState:  # button state changed?
                    prevButtonState = buttons
                    if sum(buttons) > 0:  # state changed to a new click
                        # check if the mouse was inside our 'clickable' objects
                        gotValidClick = False
                        clickableList = environmenttools.getFromNames(text_continue_practice, namespace=locals())
                        for obj in clickableList:
                            # is this object clicked on?
                            if obj.contains(SAM_mouse):
                                gotValidClick = True
                                SAM_mouse.clicked_name.append(obj.name)
                        if not gotValidClick:
                            SAM_mouse.clicked_name.append(None)
                        x, y = SAM_mouse.getPos()
                        SAM_mouse.x.append(x)
                        SAM_mouse.y.append(y)
                        buttons = SAM_mouse.getPressed()
                        SAM_mouse.leftButton.append(buttons[0])
                        SAM_mouse.midButton.append(buttons[1])
                        SAM_mouse.rightButton.append(buttons[2])
                        SAM_mouse.time.append(SAM_mouse.mouseClock.getTime())
            
            # *text_continue_practice* updates
            
            # if text_continue_practice is starting this frame...
            if text_continue_practice.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_continue_practice.frameNStart = frameN  # exact frame index
                text_continue_practice.tStart = t  # local t and not account for scr refresh
                text_continue_practice.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_continue_practice, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_continue_practice.started')
                # update status
                text_continue_practice.status = STARTED
                text_continue_practice.setAutoDraw(True)
            
            # if text_continue_practice is active this frame...
            if text_continue_practice.status == STARTED:
                # update params
                pass
            
            # *arousal_image_practice* updates
            
            # if arousal_image_practice is starting this frame...
            if arousal_image_practice.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                arousal_image_practice.frameNStart = frameN  # exact frame index
                arousal_image_practice.tStart = t  # local t and not account for scr refresh
                arousal_image_practice.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(arousal_image_practice, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'arousal_image_practice.started')
                # update status
                arousal_image_practice.status = STARTED
                arousal_image_practice.setAutoDraw(True)
            
            # if arousal_image_practice is active this frame...
            if arousal_image_practice.status == STARTED:
                # update params
                pass
            # Run 'Each Frame' code from code_10
            # In the "Each Frame" tab, check if responses are made
            if responded_slider_valence and responded_mouse_valence and responded_slider_arousal and responded_mouse_arousal:
                continueRoutine = False  # This will force the routine to end if both responses are given
            
            # Check response for Question 1
            if slider_valence_2.getRating() and not responded_slider_valence:
                responded_slider_valence = True  # Mark that Question 1 has been answered
            
            # Check response for Question 2
            if gotValidClick and not responded_mouse_valence:
                responded_mouse_valence = True # Mark that Question 2 has been answered
                
            # Check response for Question 1
            if slider_arousal.getRating() and not responded_slider_arousal:
                responded_slider_arousal = True  # Mark that Question 1 has been answered
            
            # Check response for Question 2
            if gotValidClick and not responded_mouse_arousal:
                responded_mouse_arousal = True # Mark that Question 2 has been answered
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=SAM,
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                SAM.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in SAM.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "SAM" ---
        for thisComponent in SAM.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for SAM
        SAM.tStop = globalClock.getTime(format='float')
        SAM.tStopRefresh = tThisFlipGlobal
        thisExp.addData('SAM.stopped', SAM.tStop)
        block_loop.addData('slider_valence_2.response', slider_valence_2.getRating())
        block_loop.addData('slider_valence_2.rt', slider_valence_2.getRT())
        block_loop.addData('slider_arousal.response', slider_arousal.getRating())
        block_loop.addData('slider_arousal.rt', slider_arousal.getRT())
        # store data for block_loop (TrialHandler)
        block_loop.addData('SAM_mouse.x', SAM_mouse.x)
        block_loop.addData('SAM_mouse.y', SAM_mouse.y)
        block_loop.addData('SAM_mouse.leftButton', SAM_mouse.leftButton)
        block_loop.addData('SAM_mouse.midButton', SAM_mouse.midButton)
        block_loop.addData('SAM_mouse.rightButton', SAM_mouse.rightButton)
        block_loop.addData('SAM_mouse.time', SAM_mouse.time)
        block_loop.addData('SAM_mouse.clicked_name', SAM_mouse.clicked_name)
        # Run 'End Routine' code from code_10
        responded_slider_valence = False
        responded_mouse_valence = False#
        
        responded_slider_arousal = False
        responded_mouse_arousal= False#
        # the Routine "SAM" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # --- Prepare to start Routine "Cont_or_break" ---
        # create an object to store info about Routine Cont_or_break
        Cont_or_break = data.Routine(
            name='Cont_or_break',
            components=[Instr_cont_break, Instr_cont_break_click],
        )
        Cont_or_break.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # setup some python lists for storing info about the Instr_cont_break_click
        Instr_cont_break_click.x = []
        Instr_cont_break_click.y = []
        Instr_cont_break_click.leftButton = []
        Instr_cont_break_click.midButton = []
        Instr_cont_break_click.rightButton = []
        Instr_cont_break_click.time = []
        Instr_cont_break_click.clicked_name = []
        gotValidClick = False  # until a click is received
        # store start times for Cont_or_break
        Cont_or_break.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        Cont_or_break.tStart = globalClock.getTime(format='float')
        Cont_or_break.status = STARTED
        thisExp.addData('Cont_or_break.started', Cont_or_break.tStart)
        Cont_or_break.maxDuration = None
        # keep track of which components have finished
        Cont_or_breakComponents = Cont_or_break.components
        for thisComponent in Cont_or_break.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "Cont_or_break" ---
        Cont_or_break.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisBlock_loop, 'status') and thisBlock_loop.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *Instr_cont_break* updates
            
            # if Instr_cont_break is starting this frame...
            if Instr_cont_break.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                Instr_cont_break.frameNStart = frameN  # exact frame index
                Instr_cont_break.tStart = t  # local t and not account for scr refresh
                Instr_cont_break.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(Instr_cont_break, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'Instr_cont_break.started')
                # update status
                Instr_cont_break.status = STARTED
                Instr_cont_break.setAutoDraw(True)
            
            # if Instr_cont_break is active this frame...
            if Instr_cont_break.status == STARTED:
                # update params
                pass
            # *Instr_cont_break_click* updates
            
            # if Instr_cont_break_click is starting this frame...
            if Instr_cont_break_click.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                Instr_cont_break_click.frameNStart = frameN  # exact frame index
                Instr_cont_break_click.tStart = t  # local t and not account for scr refresh
                Instr_cont_break_click.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(Instr_cont_break_click, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.addData('Instr_cont_break_click.started', t)
                # update status
                Instr_cont_break_click.status = STARTED
                Instr_cont_break_click.mouseClock.reset()
                prevButtonState = Instr_cont_break_click.getPressed()  # if button is down already this ISN'T a new click
            if Instr_cont_break_click.status == STARTED:  # only update if started and not finished!
                buttons = Instr_cont_break_click.getPressed()
                if buttons != prevButtonState:  # button state changed?
                    prevButtonState = buttons
                    if sum(buttons) > 0:  # state changed to a new click
                        # check if the mouse was inside our 'clickable' objects
                        gotValidClick = False
                        clickableList = environmenttools.getFromNames(Instr_cont_break, namespace=locals())
                        for obj in clickableList:
                            # is this object clicked on?
                            if obj.contains(Instr_cont_break_click):
                                gotValidClick = True
                                Instr_cont_break_click.clicked_name.append(obj.name)
                        if not gotValidClick:
                            Instr_cont_break_click.clicked_name.append(None)
                        x, y = Instr_cont_break_click.getPos()
                        Instr_cont_break_click.x.append(x)
                        Instr_cont_break_click.y.append(y)
                        buttons = Instr_cont_break_click.getPressed()
                        Instr_cont_break_click.leftButton.append(buttons[0])
                        Instr_cont_break_click.midButton.append(buttons[1])
                        Instr_cont_break_click.rightButton.append(buttons[2])
                        Instr_cont_break_click.time.append(Instr_cont_break_click.mouseClock.getTime())
                        if gotValidClick:
                            continueRoutine = False  # end routine on response
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=Cont_or_break,
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                Cont_or_break.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in Cont_or_break.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "Cont_or_break" ---
        for thisComponent in Cont_or_break.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for Cont_or_break
        Cont_or_break.tStop = globalClock.getTime(format='float')
        Cont_or_break.tStopRefresh = tThisFlipGlobal
        thisExp.addData('Cont_or_break.stopped', Cont_or_break.tStop)
        # store data for block_loop (TrialHandler)
        block_loop.addData('Instr_cont_break_click.x', Instr_cont_break_click.x)
        block_loop.addData('Instr_cont_break_click.y', Instr_cont_break_click.y)
        block_loop.addData('Instr_cont_break_click.leftButton', Instr_cont_break_click.leftButton)
        block_loop.addData('Instr_cont_break_click.midButton', Instr_cont_break_click.midButton)
        block_loop.addData('Instr_cont_break_click.rightButton', Instr_cont_break_click.rightButton)
        block_loop.addData('Instr_cont_break_click.time', Instr_cont_break_click.time)
        block_loop.addData('Instr_cont_break_click.clicked_name', Instr_cont_break_click.clicked_name)
        # Run 'End Routine' code from reset_trial_n
        trialNumber = 0
        # the Routine "Cont_or_break" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        # mark thisBlock_loop as finished
        if hasattr(thisBlock_loop, 'status'):
            thisBlock_loop.status = FINISHED
        # if awaiting a pause, pause now
        if block_loop.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            block_loop.status = STARTED
        thisExp.nextEntry()
        
    # completed 1.0 repeats of 'block_loop'
    block_loop.status = FINISHED
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    # --- Prepare to start Routine "Motivation_quest" ---
    # create an object to store info about Routine Motivation_quest
    Motivation_quest = data.Routine(
        name='Motivation_quest',
        components=[Mot_q, slider, PleaseclickHERE, mouse_3],
    )
    Motivation_quest.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    slider.reset()
    # setup some python lists for storing info about the mouse_3
    mouse_3.x = []
    mouse_3.y = []
    mouse_3.leftButton = []
    mouse_3.midButton = []
    mouse_3.rightButton = []
    mouse_3.time = []
    mouse_3.clicked_name = []
    gotValidClick = False  # until a click is received
    # store start times for Motivation_quest
    Motivation_quest.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    Motivation_quest.tStart = globalClock.getTime(format='float')
    Motivation_quest.status = STARTED
    thisExp.addData('Motivation_quest.started', Motivation_quest.tStart)
    Motivation_quest.maxDuration = None
    # keep track of which components have finished
    Motivation_questComponents = Motivation_quest.components
    for thisComponent in Motivation_quest.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "Motivation_quest" ---
    Motivation_quest.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *Mot_q* updates
        
        # if Mot_q is starting this frame...
        if Mot_q.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            Mot_q.frameNStart = frameN  # exact frame index
            Mot_q.tStart = t  # local t and not account for scr refresh
            Mot_q.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(Mot_q, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'Mot_q.started')
            # update status
            Mot_q.status = STARTED
            Mot_q.setAutoDraw(True)
        
        # if Mot_q is active this frame...
        if Mot_q.status == STARTED:
            # update params
            pass
        
        # *slider* updates
        
        # if slider is starting this frame...
        if slider.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            slider.frameNStart = frameN  # exact frame index
            slider.tStart = t  # local t and not account for scr refresh
            slider.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(slider, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'slider.started')
            # update status
            slider.status = STARTED
            slider.setAutoDraw(True)
        
        # if slider is active this frame...
        if slider.status == STARTED:
            # update params
            pass
        
        # *PleaseclickHERE* updates
        
        # if PleaseclickHERE is starting this frame...
        if PleaseclickHERE.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            PleaseclickHERE.frameNStart = frameN  # exact frame index
            PleaseclickHERE.tStart = t  # local t and not account for scr refresh
            PleaseclickHERE.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(PleaseclickHERE, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'PleaseclickHERE.started')
            # update status
            PleaseclickHERE.status = STARTED
            PleaseclickHERE.setAutoDraw(True)
        
        # if PleaseclickHERE is active this frame...
        if PleaseclickHERE.status == STARTED:
            # update params
            pass
        # *mouse_3* updates
        
        # if mouse_3 is starting this frame...
        if mouse_3.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            mouse_3.frameNStart = frameN  # exact frame index
            mouse_3.tStart = t  # local t and not account for scr refresh
            mouse_3.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(mouse_3, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.addData('mouse_3.started', t)
            # update status
            mouse_3.status = STARTED
            mouse_3.mouseClock.reset()
            prevButtonState = mouse_3.getPressed()  # if button is down already this ISN'T a new click
        if mouse_3.status == STARTED:  # only update if started and not finished!
            buttons = mouse_3.getPressed()
            if buttons != prevButtonState:  # button state changed?
                prevButtonState = buttons
                if sum(buttons) > 0:  # state changed to a new click
                    # check if the mouse was inside our 'clickable' objects
                    gotValidClick = False
                    clickableList = environmenttools.getFromNames(PleaseclickHERE, namespace=locals())
                    for obj in clickableList:
                        # is this object clicked on?
                        if obj.contains(mouse_3):
                            gotValidClick = True
                            mouse_3.clicked_name.append(obj.name)
                    if not gotValidClick:
                        mouse_3.clicked_name.append(None)
                    x, y = mouse_3.getPos()
                    mouse_3.x.append(x)
                    mouse_3.y.append(y)
                    buttons = mouse_3.getPressed()
                    mouse_3.leftButton.append(buttons[0])
                    mouse_3.midButton.append(buttons[1])
                    mouse_3.rightButton.append(buttons[2])
                    mouse_3.time.append(mouse_3.mouseClock.getTime())
                    if gotValidClick:
                        continueRoutine = False  # end routine on response
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=Motivation_quest,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            Motivation_quest.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in Motivation_quest.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "Motivation_quest" ---
    for thisComponent in Motivation_quest.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for Motivation_quest
    Motivation_quest.tStop = globalClock.getTime(format='float')
    Motivation_quest.tStopRefresh = tThisFlipGlobal
    thisExp.addData('Motivation_quest.stopped', Motivation_quest.tStop)
    thisExp.addData('slider.response', slider.getRating())
    thisExp.addData('slider.rt', slider.getRT())
    # store data for thisExp (ExperimentHandler)
    thisExp.addData('mouse_3.x', mouse_3.x)
    thisExp.addData('mouse_3.y', mouse_3.y)
    thisExp.addData('mouse_3.leftButton', mouse_3.leftButton)
    thisExp.addData('mouse_3.midButton', mouse_3.midButton)
    thisExp.addData('mouse_3.rightButton', mouse_3.rightButton)
    thisExp.addData('mouse_3.time', mouse_3.time)
    thisExp.addData('mouse_3.clicked_name', mouse_3.clicked_name)
    thisExp.nextEntry()
    # the Routine "Motivation_quest" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "thanks_3" ---
    # create an object to store info about Routine thanks_3
    thanks_3 = data.Routine(
        name='thanks_3',
        components=[thank_you, mouse_thanks],
    )
    thanks_3.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # setup some python lists for storing info about the mouse_thanks
    mouse_thanks.x = []
    mouse_thanks.y = []
    mouse_thanks.leftButton = []
    mouse_thanks.midButton = []
    mouse_thanks.rightButton = []
    mouse_thanks.time = []
    mouse_thanks.clicked_name = []
    gotValidClick = False  # until a click is received
    # store start times for thanks_3
    thanks_3.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    thanks_3.tStart = globalClock.getTime(format='float')
    thanks_3.status = STARTED
    thisExp.addData('thanks_3.started', thanks_3.tStart)
    thanks_3.maxDuration = None
    # keep track of which components have finished
    thanks_3Components = thanks_3.components
    for thisComponent in thanks_3.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "thanks_3" ---
    thanks_3.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *thank_you* updates
        
        # if thank_you is starting this frame...
        if thank_you.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            thank_you.frameNStart = frameN  # exact frame index
            thank_you.tStart = t  # local t and not account for scr refresh
            thank_you.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(thank_you, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'thank_you.started')
            # update status
            thank_you.status = STARTED
            thank_you.setAutoDraw(True)
        
        # if thank_you is active this frame...
        if thank_you.status == STARTED:
            # update params
            pass
        # *mouse_thanks* updates
        
        # if mouse_thanks is starting this frame...
        if mouse_thanks.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            mouse_thanks.frameNStart = frameN  # exact frame index
            mouse_thanks.tStart = t  # local t and not account for scr refresh
            mouse_thanks.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(mouse_thanks, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.addData('mouse_thanks.started', t)
            # update status
            mouse_thanks.status = STARTED
            mouse_thanks.mouseClock.reset()
            prevButtonState = mouse_thanks.getPressed()  # if button is down already this ISN'T a new click
        if mouse_thanks.status == STARTED:  # only update if started and not finished!
            buttons = mouse_thanks.getPressed()
            if buttons != prevButtonState:  # button state changed?
                prevButtonState = buttons
                if sum(buttons) > 0:  # state changed to a new click
                    # check if the mouse was inside our 'clickable' objects
                    gotValidClick = False
                    clickableList = environmenttools.getFromNames(thank_you, namespace=locals())
                    for obj in clickableList:
                        # is this object clicked on?
                        if obj.contains(mouse_thanks):
                            gotValidClick = True
                            mouse_thanks.clicked_name.append(obj.name)
                    if not gotValidClick:
                        mouse_thanks.clicked_name.append(None)
                    x, y = mouse_thanks.getPos()
                    mouse_thanks.x.append(x)
                    mouse_thanks.y.append(y)
                    buttons = mouse_thanks.getPressed()
                    mouse_thanks.leftButton.append(buttons[0])
                    mouse_thanks.midButton.append(buttons[1])
                    mouse_thanks.rightButton.append(buttons[2])
                    mouse_thanks.time.append(mouse_thanks.mouseClock.getTime())
                    if gotValidClick:
                        continueRoutine = False  # end routine on response
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=thanks_3,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            thanks_3.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in thanks_3.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "thanks_3" ---
    for thisComponent in thanks_3.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for thanks_3
    thanks_3.tStop = globalClock.getTime(format='float')
    thanks_3.tStopRefresh = tThisFlipGlobal
    thisExp.addData('thanks_3.stopped', thanks_3.tStop)
    # store data for thisExp (ExperimentHandler)
    thisExp.addData('mouse_thanks.x', mouse_thanks.x)
    thisExp.addData('mouse_thanks.y', mouse_thanks.y)
    thisExp.addData('mouse_thanks.leftButton', mouse_thanks.leftButton)
    thisExp.addData('mouse_thanks.midButton', mouse_thanks.midButton)
    thisExp.addData('mouse_thanks.rightButton', mouse_thanks.rightButton)
    thisExp.addData('mouse_thanks.time', mouse_thanks.time)
    thisExp.addData('mouse_thanks.clicked_name', mouse_thanks.clicked_name)
    thisExp.nextEntry()
    # the Routine "thanks_3" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "end_routine" ---
    # create an object to store info about Routine end_routine
    end_routine = data.Routine(
        name='end_routine',
        components=[end_message, end_message_click],
    )
    end_routine.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # setup some python lists for storing info about the end_message_click
    end_message_click.x = []
    end_message_click.y = []
    end_message_click.leftButton = []
    end_message_click.midButton = []
    end_message_click.rightButton = []
    end_message_click.time = []
    end_message_click.clicked_name = []
    gotValidClick = False  # until a click is received
    # store start times for end_routine
    end_routine.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    end_routine.tStart = globalClock.getTime(format='float')
    end_routine.status = STARTED
    thisExp.addData('end_routine.started', end_routine.tStart)
    end_routine.maxDuration = None
    # keep track of which components have finished
    end_routineComponents = end_routine.components
    for thisComponent in end_routine.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "end_routine" ---
    end_routine.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *end_message* updates
        
        # if end_message is starting this frame...
        if end_message.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            end_message.frameNStart = frameN  # exact frame index
            end_message.tStart = t  # local t and not account for scr refresh
            end_message.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(end_message, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'end_message.started')
            # update status
            end_message.status = STARTED
            end_message.setAutoDraw(True)
        
        # if end_message is active this frame...
        if end_message.status == STARTED:
            # update params
            pass
        # *end_message_click* updates
        
        # if end_message_click is starting this frame...
        if end_message_click.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            end_message_click.frameNStart = frameN  # exact frame index
            end_message_click.tStart = t  # local t and not account for scr refresh
            end_message_click.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(end_message_click, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.addData('end_message_click.started', t)
            # update status
            end_message_click.status = STARTED
            end_message_click.mouseClock.reset()
            prevButtonState = end_message_click.getPressed()  # if button is down already this ISN'T a new click
        if end_message_click.status == STARTED:  # only update if started and not finished!
            buttons = end_message_click.getPressed()
            if buttons != prevButtonState:  # button state changed?
                prevButtonState = buttons
                if sum(buttons) > 0:  # state changed to a new click
                    # check if the mouse was inside our 'clickable' objects
                    gotValidClick = False
                    clickableList = environmenttools.getFromNames(end_message, namespace=locals())
                    for obj in clickableList:
                        # is this object clicked on?
                        if obj.contains(end_message_click):
                            gotValidClick = True
                            end_message_click.clicked_name.append(obj.name)
                    if not gotValidClick:
                        end_message_click.clicked_name.append(None)
                    x, y = end_message_click.getPos()
                    end_message_click.x.append(x)
                    end_message_click.y.append(y)
                    buttons = end_message_click.getPressed()
                    end_message_click.leftButton.append(buttons[0])
                    end_message_click.midButton.append(buttons[1])
                    end_message_click.rightButton.append(buttons[2])
                    end_message_click.time.append(end_message_click.mouseClock.getTime())
                    
                    continueRoutine = False  # end routine on response
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=end_routine,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            end_routine.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in end_routine.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "end_routine" ---
    for thisComponent in end_routine.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for end_routine
    end_routine.tStop = globalClock.getTime(format='float')
    end_routine.tStopRefresh = tThisFlipGlobal
    thisExp.addData('end_routine.stopped', end_routine.tStop)
    # store data for thisExp (ExperimentHandler)
    thisExp.addData('end_message_click.x', end_message_click.x)
    thisExp.addData('end_message_click.y', end_message_click.y)
    thisExp.addData('end_message_click.leftButton', end_message_click.leftButton)
    thisExp.addData('end_message_click.midButton', end_message_click.midButton)
    thisExp.addData('end_message_click.rightButton', end_message_click.rightButton)
    thisExp.addData('end_message_click.time', end_message_click.time)
    thisExp.addData('end_message_click.clicked_name', end_message_click.clicked_name)
    thisExp.nextEntry()
    # the Routine "end_routine" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # mark experiment as finished
    endExperiment(thisExp, win=win)
    # end 'rush' mode
    core.rush(enable=False)


def saveData(thisExp):
    """
    Save data from this experiment
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    """
    filename = thisExp.dataFileName
    # these shouldn't be strictly necessary (should auto-save)
    thisExp.saveAsWideText(filename + '.csv', delim='auto')
    thisExp.saveAsPickle(filename)


def endExperiment(thisExp, win=None):
    """
    End this experiment, performing final shut down operations.
    
    This function does NOT close the window or end the Python process - use `quit` for this.
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window for this experiment.
    """
    if win is not None:
        # remove autodraw from all current components
        win.clearAutoDraw()
        # Flip one final time so any remaining win.callOnFlip() 
        # and win.timeOnFlip() tasks get executed
        win.flip()
    # return console logger level to WARNING
    logging.console.setLevel(logging.WARNING)
    # mark experiment handler as finished
    thisExp.status = FINISHED
    # run any 'at exit' functions
    for fcn in runAtExit:
        fcn()
    logging.flush()


def quit(thisExp, win=None, thisSession=None):
    """
    Fully quit, closing the window and ending the Python process.
    
    Parameters
    ==========
    win : psychopy.visual.Window
        Window to close.
    thisSession : psychopy.session.Session or None
        Handle of the Session object this experiment is being run from, if any.
    """
    thisExp.abort()  # or data files will save again on exit
    # make sure everything is closed down
    if win is not None:
        # Flip one final time so any remaining win.callOnFlip() 
        # and win.timeOnFlip() tasks get executed before quitting
        win.flip()
        win.close()
    logging.flush()
    if thisSession is not None:
        thisSession.stop()
    # terminate Python process
    core.quit()


# if running this experiment as a script...
if __name__ == '__main__':
    # call all functions in order
    expInfo = showExpInfoDlg(expInfo=expInfo)
    thisExp = setupData(expInfo=expInfo)
    logFile = setupLogging(filename=thisExp.dataFileName)
    win = setupWindow(expInfo=expInfo)
    setupDevices(expInfo=expInfo, thisExp=thisExp, win=win)
    run(
        expInfo=expInfo, 
        thisExp=thisExp, 
        win=win,
        globalClock='float'
    )
    saveData(thisExp=thisExp)
    quit(thisExp=thisExp, win=win)
