/************************ 
 * Stat_Learn_Task *
 ************************/


// store info about the experiment session:
let expName = 'stat_learn_task';  // from the Builder filename that created this script
let expInfo = {
    'participant': '',
    'age': '',
    'gender': '',
    'handedness': '',
};
let PILOTING = util.getUrlParameters().has('__pilotToken');

// Start code blocks for 'Before Experiment'

function shuffle(array) {
  let currentIndex = array.length,  randomIndex;

  // While there remain elements to shuffle.
  while (currentIndex > 0) {

    // Pick a remaining element.
    randomIndex = Math.floor(Math.random() * currentIndex);
    currentIndex--;

    // And swap it with the current element.
    [array[currentIndex], array[randomIndex]] = [
      array[randomIndex], array[currentIndex]];
  }

  return array;
}

// create a function in JS for comparing strings

function arraysEqual(arr1, arr2) {
    // Check if the arrays have the same length
    if (arr1.length !== arr2.length) {
        return false;
    }

    // Check each element in the arrays
    for (let i = 0; i < arr1.length; i++) {
        if (arr1[i] !== arr2[i]) {
            return false;
        }
    }

    // If all elements are equal, the arrays are equal
    return true;
}
// init psychoJS:
const psychoJS = new PsychoJS({
  debug: true
});

// open window:
psychoJS.openWindow({
  fullscr: true,
  color: new util.Color([0,0,0]),
  units: 'height',
  waitBlanking: true,
  backgroundImage: '',
  backgroundFit: 'none',
});
// schedule the experiment:
psychoJS.schedule(psychoJS.gui.DlgFromDict({
  dictionary: expInfo,
  title: expName
}));

const flowScheduler = new Scheduler(psychoJS);
const dialogCancelScheduler = new Scheduler(psychoJS);
psychoJS.scheduleCondition(function() { return (psychoJS.gui.dialogComponent.button === 'OK'); },flowScheduler, dialogCancelScheduler);

// flowScheduler gets run if the participants presses OK
flowScheduler.add(updateInfo); // add timeStamp
flowScheduler.add(experimentInit);
flowScheduler.add(IntroRoutineBegin());
flowScheduler.add(IntroRoutineEachFrame());
flowScheduler.add(IntroRoutineEnd());
flowScheduler.add(Welcome_messageRoutineBegin());
flowScheduler.add(Welcome_messageRoutineEachFrame());
flowScheduler.add(Welcome_messageRoutineEnd());
flowScheduler.add(Instr_1RoutineBegin());
flowScheduler.add(Instr_1RoutineEachFrame());
flowScheduler.add(Instr_1RoutineEnd());
flowScheduler.add(Instr_2RoutineBegin());
flowScheduler.add(Instr_2RoutineEachFrame());
flowScheduler.add(Instr_2RoutineEnd());
flowScheduler.add(Instr_3RoutineBegin());
flowScheduler.add(Instr_3RoutineEachFrame());
flowScheduler.add(Instr_3RoutineEnd());
const Instr_loopLoopScheduler = new Scheduler(psychoJS);
flowScheduler.add(Instr_loopLoopBegin(Instr_loopLoopScheduler));
flowScheduler.add(Instr_loopLoopScheduler);
flowScheduler.add(Instr_loopLoopEnd);


flowScheduler.add(Instr_5RoutineBegin());
flowScheduler.add(Instr_5RoutineEachFrame());
flowScheduler.add(Instr_5RoutineEnd());
const Instr_loop_2LoopScheduler = new Scheduler(psychoJS);
flowScheduler.add(Instr_loop_2LoopBegin(Instr_loop_2LoopScheduler));
flowScheduler.add(Instr_loop_2LoopScheduler);
flowScheduler.add(Instr_loop_2LoopEnd);






flowScheduler.add(Instr_7RoutineBegin());
flowScheduler.add(Instr_7RoutineEachFrame());
flowScheduler.add(Instr_7RoutineEnd());
const Feedb_instr_loopLoopScheduler = new Scheduler(psychoJS);
flowScheduler.add(Feedb_instr_loopLoopBegin(Feedb_instr_loopLoopScheduler));
flowScheduler.add(Feedb_instr_loopLoopScheduler);
flowScheduler.add(Feedb_instr_loopLoopEnd);


flowScheduler.add(Instr_8RoutineBegin());
flowScheduler.add(Instr_8RoutineEachFrame());
flowScheduler.add(Instr_8RoutineEnd());
const repeat_practice_loopLoopScheduler = new Scheduler(psychoJS);
flowScheduler.add(repeat_practice_loopLoopBegin(repeat_practice_loopLoopScheduler));
flowScheduler.add(repeat_practice_loopLoopScheduler);
flowScheduler.add(repeat_practice_loopLoopEnd);










const SAM_instr_trialsLoopScheduler = new Scheduler(psychoJS);
flowScheduler.add(SAM_instr_trialsLoopBegin(SAM_instr_trialsLoopScheduler));
flowScheduler.add(SAM_instr_trialsLoopScheduler);
flowScheduler.add(SAM_instr_trialsLoopEnd);


flowScheduler.add(SAM_1RoutineBegin());
flowScheduler.add(SAM_1RoutineEachFrame());
flowScheduler.add(SAM_1RoutineEnd());
flowScheduler.add(repeat_instructionRoutineBegin());
flowScheduler.add(repeat_instructionRoutineEachFrame());
flowScheduler.add(repeat_instructionRoutineEnd());
flowScheduler.add(pre_startRoutineBegin());
flowScheduler.add(pre_startRoutineEachFrame());
flowScheduler.add(pre_startRoutineEnd());
const block_loopLoopScheduler = new Scheduler(psychoJS);
flowScheduler.add(block_loopLoopBegin(block_loopLoopScheduler));
flowScheduler.add(block_loopLoopScheduler);
flowScheduler.add(block_loopLoopEnd);










flowScheduler.add(Motivation_questRoutineBegin());
flowScheduler.add(Motivation_questRoutineEachFrame());
flowScheduler.add(Motivation_questRoutineEnd());
flowScheduler.add(thanks_3RoutineBegin());
flowScheduler.add(thanks_3RoutineEachFrame());
flowScheduler.add(thanks_3RoutineEnd());
flowScheduler.add(end_routineRoutineBegin());
flowScheduler.add(end_routineRoutineEachFrame());
flowScheduler.add(end_routineRoutineEnd());
flowScheduler.add(quitPsychoJS, 'Thank you for your patience.', true);

// quit if user presses Cancel in dialog box:
dialogCancelScheduler.add(quitPsychoJS, 'Thank you for your patience.', false);

psychoJS.start({
  expName: expName,
  expInfo: expInfo,
  resources: [
    // resources:
    {'name': 'SAM_loop.xlsx', 'path': 'SAM_loop.xlsx'},
    {'name': 'SAM_Instr_1.jpg', 'path': 'SAM_Instr_1.jpg'},
    {'name': 'SAM_Instr_2.jpg', 'path': 'SAM_Instr_2.jpg'},
    {'name': 'SAM_Instr_3.jpg', 'path': 'SAM_Instr_3.jpg'},
    {'name': 'SAM_Instr_4.jpg', 'path': 'SAM_Instr_4.jpg'},
    {'name': 'tilburg-university7000.jpg', 'path': 'tilburg-university7000.jpg'},
    {'name': 'sel_sounds/male/be.mp3', 'path': 'sel_sounds/male/be.mp3'},
    {'name': 'default.png', 'path': 'https://pavlovia.org/assets/default/default.png'},
    {'name': 'empty.png', 'path': 'empty.png'},
    {'name': 'sam image.png', 'path': 'sam image.png'},
    {'name': 'sam arousal.png', 'path': 'sam arousal.png'},
    {'name': 'Questionnaires/BDI.xlsx', 'path': 'Questionnaires/BDI.xlsx'},
    {'name': 'Questionnaires/BFQ.xlsx', 'path': 'Questionnaires/BFQ.xlsx'},
    {'name': 'Questionnaires/PSQI-1.xlsx', 'path': 'Questionnaires/PSQI-1.xlsx'},
    {'name': 'Questionnaires/PSQI-2.xlsx', 'path': 'Questionnaires/PSQI-2.xlsx'},
    {'name': 'Questionnaires/PSS.xlsx', 'path': 'Questionnaires/PSS.xlsx'},
    {'name': 'Questionnaires/RSES.xlsx', 'path': 'Questionnaires/RSES.xlsx'},
    {'name': 'Questionnaires/SHAPS.xlsx', 'path': 'Questionnaires/SHAPS.xlsx'},
    {'name': 'questionnaires.csv', 'path': 'questionnaires.csv'},
    {'name': 'thumb_down.png', 'path': 'thumb_down.png'},
    {'name': 'thumb_up.png', 'path': 'thumb_up.png'},
    {'name': 'practice_stream_female.csv', 'path': 'practice_stream_female.csv'},
    {'name': 'practice_stream_female_trunc.csv', 'path': 'practice_stream_female_trunc.csv'},
    {'name': 'practice_stream_male.csv', 'path': 'practice_stream_male.csv'},
    {'name': 'practice_stream_male_trunc.csv', 'path': 'practice_stream_male_trunc.csv'},
    {'name': 'SAM_Instr_1.jpg', 'path': 'SAM_Instr_1.jpg'},
    {'name': 'SAM_Instr_2.jpg', 'path': 'SAM_Instr_2.jpg'},
    {'name': 'SAM_Instr_3.jpg', 'path': 'SAM_Instr_3.jpg'},
    {'name': 'SAM_Instr_4.jpg', 'path': 'SAM_Instr_4.jpg'},
    {'name': 'SAM_loop.xlsx', 'path': 'SAM_loop.xlsx'},
    {'name': 'general_stimuli_list_female.csv', 'path': 'general_stimuli_list_female.csv'},
    {'name': 'general_stimuli_list_male.csv', 'path': 'general_stimuli_list_male.csv'},
    {'name': 'sel_sounds/male/ba.mp3', 'path': 'sel_sounds/male/ba.mp3'},
    {'name': 'sel_sounds/male/be.mp3', 'path': 'sel_sounds/male/be.mp3'},
    {'name': 'sel_sounds/male/do.mp3', 'path': 'sel_sounds/male/do.mp3'},
    {'name': 'sel_sounds/male/fe.mp3', 'path': 'sel_sounds/male/fe.mp3'},
    {'name': 'sel_sounds/male/fu.mp3', 'path': 'sel_sounds/male/fu.mp3'},
    {'name': 'sel_sounds/male/ge.mp3', 'path': 'sel_sounds/male/ge.mp3'},
    {'name': 'sel_sounds/male/ko.mp3', 'path': 'sel_sounds/male/ko.mp3'},
    {'name': 'sel_sounds/male/li.mp3', 'path': 'sel_sounds/male/li.mp3'},
    {'name': 'sel_sounds/male/lu.mp3', 'path': 'sel_sounds/male/lu.mp3'},
    {'name': 'sel_sounds/male/me.mp3', 'path': 'sel_sounds/male/me.mp3'},
    {'name': 'sel_sounds/male/mo.mp3', 'path': 'sel_sounds/male/mo.mp3'},
    {'name': 'sel_sounds/male/na.mp3', 'path': 'sel_sounds/male/na.mp3'},
    {'name': 'sel_sounds/male/ni.mp3', 'path': 'sel_sounds/male/ni.mp3'},
    {'name': 'sel_sounds/male/pu.mp3', 'path': 'sel_sounds/male/pu.mp3'},
    {'name': 'sel_sounds/male/re.mp3', 'path': 'sel_sounds/male/re.mp3'},
    {'name': 'sel_sounds/male/ru.mp3', 'path': 'sel_sounds/male/ru.mp3'},
    {'name': 'sel_sounds/male/su.mp3', 'path': 'sel_sounds/male/su.mp3'},
    {'name': 'sel_sounds/male/ta.mp3', 'path': 'sel_sounds/male/ta.mp3'},
    {'name': 'sel_sounds/male/ti.mp3', 'path': 'sel_sounds/male/ti.mp3'},
    {'name': 'sel_sounds/male/vi.mp3', 'path': 'sel_sounds/male/vi.mp3'},
    {'name': 'sel_sounds/male/vo.mp3', 'path': 'sel_sounds/male/vo.mp3'},
    {'name': 'sel_sounds/male/wa.mp3', 'path': 'sel_sounds/male/wa.mp3'},
    {'name': 'sel_sounds/male/yo.mp3', 'path': 'sel_sounds/male/yo.mp3'},
    {'name': 'sel_sounds/male/zu.mp3', 'path': 'sel_sounds/male/zu.mp3'},
    {'name': 'sel_sounds/female/bo.mp3', 'path': 'sel_sounds/female/bo.mp3'},
    {'name': 'sel_sounds/female/da.mp3', 'path': 'sel_sounds/female/da.mp3'},
    {'name': 'sel_sounds/female/di.mp3', 'path': 'sel_sounds/female/di.mp3'},
    {'name': 'sel_sounds/female/du.mp3', 'path': 'sel_sounds/female/du.mp3'},
    {'name': 'sel_sounds/female/fi.mp3', 'path': 'sel_sounds/female/fi.mp3'},
    {'name': 'sel_sounds/female/fo.mp3', 'path': 'sel_sounds/female/fo.mp3'},
    {'name': 'sel_sounds/female/go.mp3', 'path': 'sel_sounds/female/go.mp3'},
    {'name': 'sel_sounds/female/he.mp3', 'path': 'sel_sounds/female/he.mp3'},
    {'name': 'sel_sounds/female/ka.mp3', 'path': 'sel_sounds/female/ka.mp3'},
    {'name': 'sel_sounds/female/ku.mp3', 'path': 'sel_sounds/female/ku.mp3'},
    {'name': 'sel_sounds/female/le.mp3', 'path': 'sel_sounds/female/le.mp3'},
    {'name': 'sel_sounds/female/lo.mp3', 'path': 'sel_sounds/female/lo.mp3'},
    {'name': 'sel_sounds/female/ma.mp3', 'path': 'sel_sounds/female/ma.mp3'},
    {'name': 'sel_sounds/female/mi.mp3', 'path': 'sel_sounds/female/mi.mp3'},
    {'name': 'sel_sounds/female/ne.mp3', 'path': 'sel_sounds/female/ne.mp3'},
    {'name': 'sel_sounds/female/pe.mp3', 'path': 'sel_sounds/female/pe.mp3'},
    {'name': 'sel_sounds/female/ra.mp3', 'path': 'sel_sounds/female/ra.mp3'},
    {'name': 'sel_sounds/female/so.mp3', 'path': 'sel_sounds/female/so.mp3'},
    {'name': 'sel_sounds/female/to.mp3', 'path': 'sel_sounds/female/to.mp3'},
    {'name': 'sel_sounds/female/vu.mp3', 'path': 'sel_sounds/female/vu.mp3'},
    {'name': 'sel_sounds/female/wu.mp3', 'path': 'sel_sounds/female/wu.mp3'},
    {'name': 'sel_sounds/female/ye.mp3', 'path': 'sel_sounds/female/ye.mp3'},
    {'name': 'sel_sounds/female/yu.mp3', 'path': 'sel_sounds/female/yu.mp3'},
    {'name': 'sel_sounds/female/za.mp3', 'path': 'sel_sounds/female/za.mp3'},
    {'name': 'stimuli_lists/unstructured/male/stream_01.csv', 'path': 'stimuli_lists/unstructured/male/stream_01.csv'},
    {'name': 'stimuli_lists/unstructured/male/stream_02.csv', 'path': 'stimuli_lists/unstructured/male/stream_02.csv'},
    {'name': 'stimuli_lists/unstructured/male/stream_03.csv', 'path': 'stimuli_lists/unstructured/male/stream_03.csv'},
    {'name': 'stimuli_lists/unstructured/male/stream_04.csv', 'path': 'stimuli_lists/unstructured/male/stream_04.csv'},
    {'name': 'stimuli_lists/unstructured/male/stream_05.csv', 'path': 'stimuli_lists/unstructured/male/stream_05.csv'},
    {'name': 'stimuli_lists/unstructured/male/stream_06.csv', 'path': 'stimuli_lists/unstructured/male/stream_06.csv'},
    {'name': 'stimuli_lists/unstructured/male/stream_07.csv', 'path': 'stimuli_lists/unstructured/male/stream_07.csv'},
    {'name': 'stimuli_lists/unstructured/male/stream_08.csv', 'path': 'stimuli_lists/unstructured/male/stream_08.csv'},
    {'name': 'stimuli_lists/unstructured/male/stream_09.csv', 'path': 'stimuli_lists/unstructured/male/stream_09.csv'},
    {'name': 'stimuli_lists/unstructured/male/stream_10.csv', 'path': 'stimuli_lists/unstructured/male/stream_10.csv'},
    {'name': 'stimuli_lists/unstructured/male/stream_11.csv', 'path': 'stimuli_lists/unstructured/male/stream_11.csv'},
    {'name': 'stimuli_lists/unstructured/male/stream_12.csv', 'path': 'stimuli_lists/unstructured/male/stream_12.csv'},
    {'name': 'stimuli_lists/unstructured/male/stream_13.csv', 'path': 'stimuli_lists/unstructured/male/stream_13.csv'},
    {'name': 'stimuli_lists/unstructured/male/stream_14.csv', 'path': 'stimuli_lists/unstructured/male/stream_14.csv'},
    {'name': 'stimuli_lists/unstructured/male/stream_15.csv', 'path': 'stimuli_lists/unstructured/male/stream_15.csv'},
    {'name': 'stimuli_lists/unstructured/male/stream_16.csv', 'path': 'stimuli_lists/unstructured/male/stream_16.csv'},
    {'name': 'stimuli_lists/unstructured/male/stream_17.csv', 'path': 'stimuli_lists/unstructured/male/stream_17.csv'},
    {'name': 'stimuli_lists/unstructured/male/stream_18.csv', 'path': 'stimuli_lists/unstructured/male/stream_18.csv'},
    {'name': 'stimuli_lists/unstructured/female/stream_01.csv', 'path': 'stimuli_lists/unstructured/female/stream_01.csv'},
    {'name': 'stimuli_lists/unstructured/female/stream_02.csv', 'path': 'stimuli_lists/unstructured/female/stream_02.csv'},
    {'name': 'stimuli_lists/unstructured/female/stream_03.csv', 'path': 'stimuli_lists/unstructured/female/stream_03.csv'},
    {'name': 'stimuli_lists/unstructured/female/stream_04.csv', 'path': 'stimuli_lists/unstructured/female/stream_04.csv'},
    {'name': 'stimuli_lists/unstructured/female/stream_05.csv', 'path': 'stimuli_lists/unstructured/female/stream_05.csv'},
    {'name': 'stimuli_lists/unstructured/female/stream_06.csv', 'path': 'stimuli_lists/unstructured/female/stream_06.csv'},
    {'name': 'stimuli_lists/unstructured/female/stream_07.csv', 'path': 'stimuli_lists/unstructured/female/stream_07.csv'},
    {'name': 'stimuli_lists/unstructured/female/stream_08.csv', 'path': 'stimuli_lists/unstructured/female/stream_08.csv'},
    {'name': 'stimuli_lists/unstructured/female/stream_09.csv', 'path': 'stimuli_lists/unstructured/female/stream_09.csv'},
    {'name': 'stimuli_lists/unstructured/female/stream_10.csv', 'path': 'stimuli_lists/unstructured/female/stream_10.csv'},
    {'name': 'stimuli_lists/unstructured/female/stream_11.csv', 'path': 'stimuli_lists/unstructured/female/stream_11.csv'},
    {'name': 'stimuli_lists/unstructured/female/stream_12.csv', 'path': 'stimuli_lists/unstructured/female/stream_12.csv'},
    {'name': 'stimuli_lists/unstructured/female/stream_13.csv', 'path': 'stimuli_lists/unstructured/female/stream_13.csv'},
    {'name': 'stimuli_lists/unstructured/female/stream_14.csv', 'path': 'stimuli_lists/unstructured/female/stream_14.csv'},
    {'name': 'stimuli_lists/unstructured/female/stream_15.csv', 'path': 'stimuli_lists/unstructured/female/stream_15.csv'},
    {'name': 'stimuli_lists/unstructured/female/stream_16.csv', 'path': 'stimuli_lists/unstructured/female/stream_16.csv'},
    {'name': 'stimuli_lists/unstructured/female/stream_17.csv', 'path': 'stimuli_lists/unstructured/female/stream_17.csv'},
    {'name': 'stimuli_lists/unstructured/female/stream_18.csv', 'path': 'stimuli_lists/unstructured/female/stream_18.csv'},
    {'name': 'stimuli_lists/structured/male/stream_01.csv', 'path': 'stimuli_lists/structured/male/stream_01.csv'},
    {'name': 'stimuli_lists/structured/male/stream_02.csv', 'path': 'stimuli_lists/structured/male/stream_02.csv'},
    {'name': 'stimuli_lists/structured/male/stream_03.csv', 'path': 'stimuli_lists/structured/male/stream_03.csv'},
    {'name': 'stimuli_lists/structured/male/stream_04.csv', 'path': 'stimuli_lists/structured/male/stream_04.csv'},
    {'name': 'stimuli_lists/structured/male/stream_05.csv', 'path': 'stimuli_lists/structured/male/stream_05.csv'},
    {'name': 'stimuli_lists/structured/male/stream_06.csv', 'path': 'stimuli_lists/structured/male/stream_06.csv'},
    {'name': 'stimuli_lists/structured/male/stream_07.csv', 'path': 'stimuli_lists/structured/male/stream_07.csv'},
    {'name': 'stimuli_lists/structured/male/stream_08.csv', 'path': 'stimuli_lists/structured/male/stream_08.csv'},
    {'name': 'stimuli_lists/structured/male/stream_09.csv', 'path': 'stimuli_lists/structured/male/stream_09.csv'},
    {'name': 'stimuli_lists/structured/male/stream_10.csv', 'path': 'stimuli_lists/structured/male/stream_10.csv'},
    {'name': 'stimuli_lists/structured/male/stream_11.csv', 'path': 'stimuli_lists/structured/male/stream_11.csv'},
    {'name': 'stimuli_lists/structured/male/stream_12.csv', 'path': 'stimuli_lists/structured/male/stream_12.csv'},
    {'name': 'stimuli_lists/structured/male/stream_13.csv', 'path': 'stimuli_lists/structured/male/stream_13.csv'},
    {'name': 'stimuli_lists/structured/male/stream_14.csv', 'path': 'stimuli_lists/structured/male/stream_14.csv'},
    {'name': 'stimuli_lists/structured/male/stream_15.csv', 'path': 'stimuli_lists/structured/male/stream_15.csv'},
    {'name': 'stimuli_lists/structured/male/stream_16.csv', 'path': 'stimuli_lists/structured/male/stream_16.csv'},
    {'name': 'stimuli_lists/structured/male/stream_17.csv', 'path': 'stimuli_lists/structured/male/stream_17.csv'},
    {'name': 'stimuli_lists/structured/male/stream_18.csv', 'path': 'stimuli_lists/structured/male/stream_18.csv'},
    {'name': 'stimuli_lists/structured/male/stream_19.csv', 'path': 'stimuli_lists/structured/male/stream_19.csv'},
    {'name': 'stimuli_lists/structured/male/stream_20.csv', 'path': 'stimuli_lists/structured/male/stream_20.csv'},
    {'name': 'stimuli_lists/structured/male/stream_21.csv', 'path': 'stimuli_lists/structured/male/stream_21.csv'},
    {'name': 'stimuli_lists/structured/male/stream_22.csv', 'path': 'stimuli_lists/structured/male/stream_22.csv'},
    {'name': 'stimuli_lists/structured/male/stream_23.csv', 'path': 'stimuli_lists/structured/male/stream_23.csv'},
    {'name': 'stimuli_lists/structured/male/stream_24.csv', 'path': 'stimuli_lists/structured/male/stream_24.csv'},
    {'name': 'stimuli_lists/structured/male/stream_25.csv', 'path': 'stimuli_lists/structured/male/stream_25.csv'},
    {'name': 'stimuli_lists/structured/male/stream_26.csv', 'path': 'stimuli_lists/structured/male/stream_26.csv'},
    {'name': 'stimuli_lists/structured/male/stream_27.csv', 'path': 'stimuli_lists/structured/male/stream_27.csv'},
    {'name': 'stimuli_lists/structured/male/stream_28.csv', 'path': 'stimuli_lists/structured/male/stream_28.csv'},
    {'name': 'stimuli_lists/structured/male/stream_29.csv', 'path': 'stimuli_lists/structured/male/stream_29.csv'},
    {'name': 'stimuli_lists/structured/male/stream_30.csv', 'path': 'stimuli_lists/structured/male/stream_30.csv'},
    {'name': 'stimuli_lists/structured/male/stream_31.csv', 'path': 'stimuli_lists/structured/male/stream_31.csv'},
    {'name': 'stimuli_lists/structured/male/stream_32.csv', 'path': 'stimuli_lists/structured/male/stream_32.csv'},
    {'name': 'stimuli_lists/structured/male/stream_33.csv', 'path': 'stimuli_lists/structured/male/stream_33.csv'},
    {'name': 'stimuli_lists/structured/male/stream_34.csv', 'path': 'stimuli_lists/structured/male/stream_34.csv'},
    {'name': 'stimuli_lists/structured/male/stream_35.csv', 'path': 'stimuli_lists/structured/male/stream_35.csv'},
    {'name': 'stimuli_lists/structured/male/stream_36.csv', 'path': 'stimuli_lists/structured/male/stream_36.csv'},
    {'name': 'stimuli_lists/structured/male/stream_37.csv', 'path': 'stimuli_lists/structured/male/stream_37.csv'},
    {'name': 'stimuli_lists/structured/male/stream_38.csv', 'path': 'stimuli_lists/structured/male/stream_38.csv'},
    {'name': 'stimuli_lists/structured/male/stream_39.csv', 'path': 'stimuli_lists/structured/male/stream_39.csv'},
    {'name': 'stimuli_lists/structured/male/stream_40.csv', 'path': 'stimuli_lists/structured/male/stream_40.csv'},
    {'name': 'stimuli_lists/structured/male/stream_41.csv', 'path': 'stimuli_lists/structured/male/stream_41.csv'},
    {'name': 'stimuli_lists/structured/male/stream_42.csv', 'path': 'stimuli_lists/structured/male/stream_42.csv'},
    {'name': 'stimuli_lists/structured/male/stream_43.csv', 'path': 'stimuli_lists/structured/male/stream_43.csv'},
    {'name': 'stimuli_lists/structured/male/stream_44.csv', 'path': 'stimuli_lists/structured/male/stream_44.csv'},
    {'name': 'stimuli_lists/structured/male/stream_45.csv', 'path': 'stimuli_lists/structured/male/stream_45.csv'},
    {'name': 'stimuli_lists/structured/male/stream_46.csv', 'path': 'stimuli_lists/structured/male/stream_46.csv'},
    {'name': 'stimuli_lists/structured/male/stream_47.csv', 'path': 'stimuli_lists/structured/male/stream_47.csv'},
    {'name': 'stimuli_lists/structured/male/stream_48.csv', 'path': 'stimuli_lists/structured/male/stream_48.csv'},
    {'name': 'stimuli_lists/structured/male/stream_49.csv', 'path': 'stimuli_lists/structured/male/stream_49.csv'},
    {'name': 'stimuli_lists/structured/male/stream_50.csv', 'path': 'stimuli_lists/structured/male/stream_50.csv'},
    {'name': 'stimuli_lists/structured/male/stream_51.csv', 'path': 'stimuli_lists/structured/male/stream_51.csv'},
    {'name': 'stimuli_lists/structured/male/stream_52.csv', 'path': 'stimuli_lists/structured/male/stream_52.csv'},
    {'name': 'stimuli_lists/structured/male/stream_53.csv', 'path': 'stimuli_lists/structured/male/stream_53.csv'},
    {'name': 'stimuli_lists/structured/male/stream_54.csv', 'path': 'stimuli_lists/structured/male/stream_54.csv'},
    {'name': 'stimuli_lists/structured/male/stream_55.csv', 'path': 'stimuli_lists/structured/male/stream_55.csv'},
    {'name': 'stimuli_lists/structured/male/stream_56.csv', 'path': 'stimuli_lists/structured/male/stream_56.csv'},
    {'name': 'stimuli_lists/structured/male/stream_57.csv', 'path': 'stimuli_lists/structured/male/stream_57.csv'},
    {'name': 'stimuli_lists/structured/male/stream_58.csv', 'path': 'stimuli_lists/structured/male/stream_58.csv'},
    {'name': 'stimuli_lists/structured/male/stream_59.csv', 'path': 'stimuli_lists/structured/male/stream_59.csv'},
    {'name': 'stimuli_lists/structured/male/stream_60.csv', 'path': 'stimuli_lists/structured/male/stream_60.csv'},
    {'name': 'stimuli_lists/structured/male/stream_61.csv', 'path': 'stimuli_lists/structured/male/stream_61.csv'},
    {'name': 'stimuli_lists/structured/male/stream_62.csv', 'path': 'stimuli_lists/structured/male/stream_62.csv'},
    {'name': 'stimuli_lists/structured/male/stream_63.csv', 'path': 'stimuli_lists/structured/male/stream_63.csv'},
    {'name': 'stimuli_lists/structured/male/stream_64.csv', 'path': 'stimuli_lists/structured/male/stream_64.csv'},
    {'name': 'stimuli_lists/structured/male/stream_65.csv', 'path': 'stimuli_lists/structured/male/stream_65.csv'},
    {'name': 'stimuli_lists/structured/male/stream_66.csv', 'path': 'stimuli_lists/structured/male/stream_66.csv'},
    {'name': 'stimuli_lists/structured/male/stream_67.csv', 'path': 'stimuli_lists/structured/male/stream_67.csv'},
    {'name': 'stimuli_lists/structured/male/stream_68.csv', 'path': 'stimuli_lists/structured/male/stream_68.csv'},
    {'name': 'stimuli_lists/structured/male/stream_69.csv', 'path': 'stimuli_lists/structured/male/stream_69.csv'},
    {'name': 'stimuli_lists/structured/male/stream_70.csv', 'path': 'stimuli_lists/structured/male/stream_70.csv'},
    {'name': 'stimuli_lists/structured/male/stream_71.csv', 'path': 'stimuli_lists/structured/male/stream_71.csv'},
    {'name': 'stimuli_lists/structured/male/stream_72.csv', 'path': 'stimuli_lists/structured/male/stream_72.csv'},
    {'name': 'stimuli_lists/structured/female/stream_01.csv', 'path': 'stimuli_lists/structured/female/stream_01.csv'},
    {'name': 'stimuli_lists/structured/female/stream_02.csv', 'path': 'stimuli_lists/structured/female/stream_02.csv'},
    {'name': 'stimuli_lists/structured/female/stream_03.csv', 'path': 'stimuli_lists/structured/female/stream_03.csv'},
    {'name': 'stimuli_lists/structured/female/stream_04.csv', 'path': 'stimuli_lists/structured/female/stream_04.csv'},
    {'name': 'stimuli_lists/structured/female/stream_05.csv', 'path': 'stimuli_lists/structured/female/stream_05.csv'},
    {'name': 'stimuli_lists/structured/female/stream_06.csv', 'path': 'stimuli_lists/structured/female/stream_06.csv'},
    {'name': 'stimuli_lists/structured/female/stream_07.csv', 'path': 'stimuli_lists/structured/female/stream_07.csv'},
    {'name': 'stimuli_lists/structured/female/stream_08.csv', 'path': 'stimuli_lists/structured/female/stream_08.csv'},
    {'name': 'stimuli_lists/structured/female/stream_09.csv', 'path': 'stimuli_lists/structured/female/stream_09.csv'},
    {'name': 'stimuli_lists/structured/female/stream_10.csv', 'path': 'stimuli_lists/structured/female/stream_10.csv'},
    {'name': 'stimuli_lists/structured/female/stream_11.csv', 'path': 'stimuli_lists/structured/female/stream_11.csv'},
    {'name': 'stimuli_lists/structured/female/stream_12.csv', 'path': 'stimuli_lists/structured/female/stream_12.csv'},
    {'name': 'stimuli_lists/structured/female/stream_13.csv', 'path': 'stimuli_lists/structured/female/stream_13.csv'},
    {'name': 'stimuli_lists/structured/female/stream_14.csv', 'path': 'stimuli_lists/structured/female/stream_14.csv'},
    {'name': 'stimuli_lists/structured/female/stream_15.csv', 'path': 'stimuli_lists/structured/female/stream_15.csv'},
    {'name': 'stimuli_lists/structured/female/stream_16.csv', 'path': 'stimuli_lists/structured/female/stream_16.csv'},
    {'name': 'stimuli_lists/structured/female/stream_17.csv', 'path': 'stimuli_lists/structured/female/stream_17.csv'},
    {'name': 'stimuli_lists/structured/female/stream_18.csv', 'path': 'stimuli_lists/structured/female/stream_18.csv'},
    {'name': 'stimuli_lists/structured/female/stream_19.csv', 'path': 'stimuli_lists/structured/female/stream_19.csv'},
    {'name': 'stimuli_lists/structured/female/stream_20.csv', 'path': 'stimuli_lists/structured/female/stream_20.csv'},
    {'name': 'stimuli_lists/structured/female/stream_21.csv', 'path': 'stimuli_lists/structured/female/stream_21.csv'},
    {'name': 'stimuli_lists/structured/female/stream_22.csv', 'path': 'stimuli_lists/structured/female/stream_22.csv'},
    {'name': 'stimuli_lists/structured/female/stream_23.csv', 'path': 'stimuli_lists/structured/female/stream_23.csv'},
    {'name': 'stimuli_lists/structured/female/stream_24.csv', 'path': 'stimuli_lists/structured/female/stream_24.csv'},
    {'name': 'stimuli_lists/structured/female/stream_25.csv', 'path': 'stimuli_lists/structured/female/stream_25.csv'},
    {'name': 'stimuli_lists/structured/female/stream_26.csv', 'path': 'stimuli_lists/structured/female/stream_26.csv'},
    {'name': 'stimuli_lists/structured/female/stream_27.csv', 'path': 'stimuli_lists/structured/female/stream_27.csv'},
    {'name': 'stimuli_lists/structured/female/stream_28.csv', 'path': 'stimuli_lists/structured/female/stream_28.csv'},
    {'name': 'stimuli_lists/structured/female/stream_29.csv', 'path': 'stimuli_lists/structured/female/stream_29.csv'},
    {'name': 'stimuli_lists/structured/female/stream_30.csv', 'path': 'stimuli_lists/structured/female/stream_30.csv'},
    {'name': 'stimuli_lists/structured/female/stream_31.csv', 'path': 'stimuli_lists/structured/female/stream_31.csv'},
    {'name': 'stimuli_lists/structured/female/stream_32.csv', 'path': 'stimuli_lists/structured/female/stream_32.csv'},
    {'name': 'stimuli_lists/structured/female/stream_33.csv', 'path': 'stimuli_lists/structured/female/stream_33.csv'},
    {'name': 'stimuli_lists/structured/female/stream_34.csv', 'path': 'stimuli_lists/structured/female/stream_34.csv'},
    {'name': 'stimuli_lists/structured/female/stream_35.csv', 'path': 'stimuli_lists/structured/female/stream_35.csv'},
    {'name': 'stimuli_lists/structured/female/stream_36.csv', 'path': 'stimuli_lists/structured/female/stream_36.csv'},
    {'name': 'stimuli_lists/structured/female/stream_37.csv', 'path': 'stimuli_lists/structured/female/stream_37.csv'},
    {'name': 'stimuli_lists/structured/female/stream_38.csv', 'path': 'stimuli_lists/structured/female/stream_38.csv'},
    {'name': 'stimuli_lists/structured/female/stream_39.csv', 'path': 'stimuli_lists/structured/female/stream_39.csv'},
    {'name': 'stimuli_lists/structured/female/stream_40.csv', 'path': 'stimuli_lists/structured/female/stream_40.csv'},
    {'name': 'stimuli_lists/structured/female/stream_41.csv', 'path': 'stimuli_lists/structured/female/stream_41.csv'},
    {'name': 'stimuli_lists/structured/female/stream_42.csv', 'path': 'stimuli_lists/structured/female/stream_42.csv'},
    {'name': 'stimuli_lists/structured/female/stream_43.csv', 'path': 'stimuli_lists/structured/female/stream_43.csv'},
    {'name': 'stimuli_lists/structured/female/stream_44.csv', 'path': 'stimuli_lists/structured/female/stream_44.csv'},
    {'name': 'stimuli_lists/structured/female/stream_45.csv', 'path': 'stimuli_lists/structured/female/stream_45.csv'},
    {'name': 'stimuli_lists/structured/female/stream_46.csv', 'path': 'stimuli_lists/structured/female/stream_46.csv'},
    {'name': 'stimuli_lists/structured/female/stream_47.csv', 'path': 'stimuli_lists/structured/female/stream_47.csv'},
    {'name': 'stimuli_lists/structured/female/stream_48.csv', 'path': 'stimuli_lists/structured/female/stream_48.csv'},
    {'name': 'stimuli_lists/structured/female/stream_49.csv', 'path': 'stimuli_lists/structured/female/stream_49.csv'},
    {'name': 'stimuli_lists/structured/female/stream_50.csv', 'path': 'stimuli_lists/structured/female/stream_50.csv'},
    {'name': 'stimuli_lists/structured/female/stream_51.csv', 'path': 'stimuli_lists/structured/female/stream_51.csv'},
    {'name': 'stimuli_lists/structured/female/stream_52.csv', 'path': 'stimuli_lists/structured/female/stream_52.csv'},
    {'name': 'stimuli_lists/structured/female/stream_53.csv', 'path': 'stimuli_lists/structured/female/stream_53.csv'},
    {'name': 'stimuli_lists/structured/female/stream_54.csv', 'path': 'stimuli_lists/structured/female/stream_54.csv'},
    {'name': 'stimuli_lists/structured/female/stream_55.csv', 'path': 'stimuli_lists/structured/female/stream_55.csv'},
    {'name': 'stimuli_lists/structured/female/stream_56.csv', 'path': 'stimuli_lists/structured/female/stream_56.csv'},
    {'name': 'stimuli_lists/structured/female/stream_57.csv', 'path': 'stimuli_lists/structured/female/stream_57.csv'},
    {'name': 'stimuli_lists/structured/female/stream_58.csv', 'path': 'stimuli_lists/structured/female/stream_58.csv'},
    {'name': 'stimuli_lists/structured/female/stream_59.csv', 'path': 'stimuli_lists/structured/female/stream_59.csv'},
    {'name': 'stimuli_lists/structured/female/stream_60.csv', 'path': 'stimuli_lists/structured/female/stream_60.csv'},
    {'name': 'stimuli_lists/structured/female/stream_61.csv', 'path': 'stimuli_lists/structured/female/stream_61.csv'},
    {'name': 'stimuli_lists/structured/female/stream_62.csv', 'path': 'stimuli_lists/structured/female/stream_62.csv'},
    {'name': 'stimuli_lists/structured/female/stream_63.csv', 'path': 'stimuli_lists/structured/female/stream_63.csv'},
    {'name': 'stimuli_lists/structured/female/stream_64.csv', 'path': 'stimuli_lists/structured/female/stream_64.csv'},
    {'name': 'stimuli_lists/structured/female/stream_65.csv', 'path': 'stimuli_lists/structured/female/stream_65.csv'},
    {'name': 'stimuli_lists/structured/female/stream_66.csv', 'path': 'stimuli_lists/structured/female/stream_66.csv'},
    {'name': 'stimuli_lists/structured/female/stream_67.csv', 'path': 'stimuli_lists/structured/female/stream_67.csv'},
    {'name': 'stimuli_lists/structured/female/stream_68.csv', 'path': 'stimuli_lists/structured/female/stream_68.csv'},
    {'name': 'stimuli_lists/structured/female/stream_69.csv', 'path': 'stimuli_lists/structured/female/stream_69.csv'},
    {'name': 'stimuli_lists/structured/female/stream_70.csv', 'path': 'stimuli_lists/structured/female/stream_70.csv'},
    {'name': 'stimuli_lists/structured/female/stream_71.csv', 'path': 'stimuli_lists/structured/female/stream_71.csv'},
    {'name': 'stimuli_lists/structured/female/stream_72.csv', 'path': 'stimuli_lists/structured/female/stream_72.csv'},
  ]
});

psychoJS.experimentLogger.setLevel(core.Logger.ServerLevel.DEBUG);


var currentLoop;
var frameDur;
async function updateInfo() {
  currentLoop = psychoJS.experiment;  // right now there are no loops
  expInfo['date'] = util.MonotonicClock.getDateStr();  // add a simple timestamp
  expInfo['expName'] = expName;
  expInfo['psychopyVersion'] = '2025.1.1';
  expInfo['OS'] = window.navigator.platform;


  // store frame rate of monitor if we can measure it successfully
  expInfo['frameRate'] = psychoJS.window.getActualFrameRate();
  if (typeof expInfo['frameRate'] !== 'undefined')
    frameDur = 1.0 / Math.round(expInfo['frameRate']);
  else
    frameDur = 1.0 / 60.0; // couldn't get a reliable measure so guess

  // add info from the URL:
  util.addInfoFromUrl(expInfo);
  

  
  psychoJS.experiment.dataFileName = (("." + "/") + `data/${expInfo["participant"]}_${expName}_${expInfo["date"]}`);
  psychoJS.experiment.field_separator = '\t';


  return Scheduler.Event.NEXT;
}


var IntroClock;
var ID;
var feedback_cond;
var feedb_instr_go;
var pos_feedback;
var neg_feedback;
var stimuli_list;
var sample_sound;
var sample_syll;
var practice_stream;
var practice_stream_trunc;
var target_syll_path;
var coor_x1;
var coor_x2;
var coor_x3;
var coor_x4;
var coor_y1;
var coor_y2;
var coor_y3;
var coor_y4;
var quest1;
var quest2;
var quest3;
var quest4;
var seq;
var Questionnaires;
var coor_x5;
var coor_y5;
var Welcome_messageClock;
var image;
var text_5;
var mouse;
var Instr_1Clock;
var Instr_text_1;
var key_resp_inst;
var Instr_text_2;
var Instr_1_click;
var Instr_2Clock;
var Instr_2_text_1;
var Instr_2_text_2;
var Instr_2_click;
var Instr_3Clock;
var text_3;
var Instr_4Clock;
var sound_pract_trunc;
var text_4;
var Instr_5Clock;
var Instr_5_text;
var Instr_5_text_2;
var click_Instr_5;
var go_routineClock;
var trialNumber;
var go_target;
var Target_infoClock;
var text_2;
var target_wind;
var sound_target_info;
var Instr_6Clock;
var sound_pract_trunc_2;
var text_7;
var Instr_7Clock;
var feedb_InstrClock;
var pos_image;
var neg_image;
var Feedb_instr;
var Instr_feedb;
var instr_feedb_click;
var Instr_8Clock;
var text_8Instr_8_text_1;
var Instr_8_text_2;
var click_instr_8;
var TrialClock;
var Syllable;
var key_resp;
var target_syll;
var target_appeared;
var accuracy;
var is_recording;
var TargetClock;
var ImageTimerClock;
var time_image;
var show_image;
var target_pos;
var target_rep;
var resp_corr;
var feedb_image;
var break_loopClock;
var msg;
var repeat_practiceClock;
var practice_message;
var repeat_pract_mouse;
var repeat_practice_resp;
var practice_message_2;
var SAM_instr_loopClock;
var SAM_slides;
var SAM_instr_loop_mouse;
var SAM_1Clock;
var text_1_SAM_2;
var ValenceImg_2;
var text_valence_2;
var slider_valence;
var text_arousal;
var slider_arousal_1;
var SAM1_mouse_2;
var text_continue_2;
var arousal_image;
var responded_slider_valence;
var responded_mouse_valence;
var responded_slider_arousal;
var responded_mouse_arousal;
var repeat_instructionClock;
var rep_instr_text;
var repeat_instr_mouse;
var pre_startClock;
var pre_start_text;
var SAMClock;
var text_1_SAM_practice;
var ValenceImg_practice;
var text_valence_practice;
var slider_valence_2;
var text_arousal_practice;
var slider_arousal;
var SAM_mouse;
var text_continue_practice;
var arousal_image_practice;
var Cont_or_breakClock;
var Instr_cont_break;
var Instr_cont_break_click;
var Motivation_questClock;
var Mot_q;
var slider;
var PleaseclickHERE;
var mouse_3;
var thanks_3Clock;
var thank_you;
var mouse_thanks;
var end_routineClock;
var end_message;
var end_message_click;
var globalClock;
var routineTimer;
async function experimentInit() {
  // Initialize components for Routine "Intro"
  IntroClock = new util.Clock();
  // Run 'Begin Experiment' code from code
  ID = Number.parseInt(expInfo["participant"]);
  //ID =  psychoJS.experiment.experimentInfo['participant'];
  console.log(("participant ID is " + ID));
  
  /*
  if (((ID % 2) === 0)) {
      rew_cond = 1;
  } else {
      rew_cond = 0;
  }
  */
  
  let series = [];
  for (let i = 0; i < 200; i++) {
      series = series.concat([1, 1, 0, 0]);
  }
  
  //console.log(series);
  feedback_cond = series[ID-1];
  console.log(feedback_cond);
  if ((feedback_cond === 1)) {
      feedb_instr_go = 1;
      pos_feedback = "thumb_up.png";
      neg_feedback = "thumb_down.png";
  }
  if ((feedback_cond === 0)) {
      feedb_instr_go = 0;
      pos_feedback = "empty.png";
      neg_feedback = "empty.png";
  }
  if (((ID % 2) === 1)) {
      stimuli_list = "general_stimuli_list_female.csv";
      sample_sound = "sel_sounds/female/za.mp3";
      sample_syll = "du";
      practice_stream = "practice_stream_female.csv";
      practice_stream_trunc = "practice_stream_female_trunc.csv";
      target_syll_path = "sel_sounds/female/";
  } else {
      stimuli_list = "general_stimuli_list_male.csv";
      sample_sound = "sel_sounds/male/be.mp3";
      sample_syll = "be";
      practice_stream = "practice_stream_male.csv";
      practice_stream_trunc = "practice_stream_male_trunc.csv";
      target_syll_path = "sel_sounds/male/";
  }
  //console.log(("the stimuli list is " + stimuli_list));
  //console.log(("tsample sound is " + sample_sound));
  //console.log(("practice_stream_trunc sound is " + practice_stream_trunc));
  
  // Run 'Begin Experiment' code from param_question
  // import * as random from 'random';
  //seq = [0, 1, 2];
  //shuffle(seq);
  //Questionnaires = ["Questionnaires/LSRPS.xlsx", "Questionnaires/BDI.xlsx", "Questionnaires/MPQ.xlsx"];
  coor_x1 = (- 0.6);
  coor_x2 = (- 0.2);
  coor_x3 = 0.2;
  coor_x4 = 0.6;
  coor_y1 = (- 0.2);
  coor_y2 = (- 0.2);
  coor_y3 = (- 0.2);
  coor_y4 = (- 0.2);
  quest1 = "1 = Disagree strongly";
  quest2 = "2 = Disagree somewhat";
  quest3 = "3 = Agree somewhat";
  quest4 = "4 = Agree strongly";
  
  // Run 'Begin Experiment' code from param_question_2
  // import * as random from 'random';
  seq = [0, 1, 2,3,4,5 ];
  shuffle(seq); // randomize the order
  // console.log(seq)
  
  Questionnaires = ["Questionnaires/PSS.xlsx", "Questionnaires/BDI.xlsx",
  "Questionnaires/RSES.xlsx", "Questionnaires/BFQ.xlsx","Questionnaires/SHAPS.xlsx", 
  "Questionnaires/PSQI.xlsx"];
  
  coor_x1 = (- 0.6);
  coor_x2 = (- 0.2);
  coor_x3 = 0.2;
  coor_x4 = 0.6;
  coor_x5 = 1;
  coor_y1 = (- 0.2);
  coor_y2 = (- 0.2);
  coor_y3 = (- 0.2);
  coor_y4 = (- 0.2);
  coor_y5 = -0.2;
  quest1 = "1 = Disagree strongly";
  quest2 = "2 = Disagree somewhat";
  quest3 = "3 = Agree somewhat";
  quest4 = "4 = Agree strongly";
  
  // Initialize components for Routine "Welcome_message"
  Welcome_messageClock = new util.Clock();
  image = new visual.ImageStim({
    win : psychoJS.window,
    name : 'image', units : undefined, 
    image : 'tilburg-university7000.jpg', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0, 0.25], 
    draggable: false,
    size : [0.5, 0.28],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : 0.0 
  });
  text_5 = new visual.TextStim({
    win: psychoJS.window,
    name: 'text_5',
    text: 'Welcome to this study!\n\n\n\nPlease click HERE with the mouse to continue!',
    font: 'Open Sans',
    units: undefined, 
    pos: [0, (- 0.1)], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -1.0 
  });
  
  mouse = new core.Mouse({
    win: psychoJS.window,
  });
  mouse.mouseClock = new util.Clock();
  // Initialize components for Routine "Instr_1"
  Instr_1Clock = new util.Clock();
  Instr_text_1 = new visual.TextStim({
    win: psychoJS.window,
    name: 'Instr_text_1',
    text: 'In this task, you will hear a sequence of syllables played in rapid succession. \n\n',
    font: 'Open Sans',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  key_resp_inst = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  Instr_text_2 = new visual.TextStim({
    win: psychoJS.window,
    name: 'Instr_text_2',
    text: 'Please click HERE to continue',
    font: 'Open Sans',
    units: undefined, 
    pos: [0, (- 0.4)], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -2.0 
  });
  
  Instr_1_click = new core.Mouse({
    win: psychoJS.window,
  });
  Instr_1_click.mouseClock = new util.Clock();
  // Initialize components for Routine "Instr_2"
  Instr_2Clock = new util.Clock();
  Instr_2_text_1 = new visual.TextStim({
    win: psychoJS.window,
    name: 'Instr_2_text_1',
    text: 'One syllable will sound like the following:\n\n',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  sample_sound = new sound.Sound({
      win: psychoJS.window,
      value: 'A',
      secs: (- 1),
      });
  sample_sound.setVolume(1.0);
  sample_sound.isPlaying = false;
  sample_sound.isFinished = false;
  Instr_2_text_2 = new visual.TextStim({
    win: psychoJS.window,
    name: 'Instr_2_text_2',
    text: 'Please click HERE to continue',
    font: 'Open Sans',
    units: undefined, 
    pos: [0, (- 0.4)], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -2.0 
  });
  
  Instr_2_click = new core.Mouse({
    win: psychoJS.window,
  });
  Instr_2_click.mouseClock = new util.Clock();
  // Initialize components for Routine "Instr_3"
  Instr_3Clock = new util.Clock();
  text_3 = new visual.TextStim({
    win: psychoJS.window,
    name: 'text_3',
    text: 'More syllables will sound like the following:',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  // Initialize components for Routine "Instr_4"
  Instr_4Clock = new util.Clock();
  sound_pract_trunc = new sound.Sound({
      win: psychoJS.window,
      value: 'A',
      secs: (- 1),
      });
  sound_pract_trunc.setVolume(1.0);
  sound_pract_trunc.isPlaying = false;
  sound_pract_trunc.isFinished = false;
  text_4 = new visual.TextStim({
    win: psychoJS.window,
    name: 'text_4',
    text: 'More syllables will sound like the following:',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -1.0 
  });
  
  // Initialize components for Routine "Instr_5"
  Instr_5Clock = new util.Clock();
  Instr_5_text = new visual.TextStim({
    win: psychoJS.window,
    name: 'Instr_5_text',
    text: 'Your job in this task is to press the ‘space bar’ every time you hear the syllable that you will hear played at the beginning of the trial.\n\nPlease try to press the space bar as quickly and as accurately as possible. \n\nYou will also see the target syllable displayed at the bottom of the screen throughout the entire trial.',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  Instr_5_text_2 = new visual.TextStim({
    win: psychoJS.window,
    name: 'Instr_5_text_2',
    text: 'Please click HERE to see an example',
    font: 'Open Sans',
    units: undefined, 
    pos: [0, (- 0.4)], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -1.0 
  });
  
  click_Instr_5 = new core.Mouse({
    win: psychoJS.window,
  });
  click_Instr_5.mouseClock = new util.Clock();
  // Initialize components for Routine "go_routine"
  go_routineClock = new util.Clock();
  // Run 'Begin Experiment' code from code_5
  trialNumber = 0;
  go_target=0;
  // Initialize components for Routine "Target_info"
  Target_infoClock = new util.Clock();
  text_2 = new visual.TextStim({
    win: psychoJS.window,
    name: 'text_2',
    text: '',
    font: 'Open Sans',
    units: undefined, 
    pos: [0, 0.25], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -1.0 
  });
  
  target_wind = new visual.TextStim({
    win: psychoJS.window,
    name: 'target_wind',
    text: '',
    font: 'Open Sans',
    units: undefined, 
    pos: [0, (- 0.3)], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -2.0 
  });
  
  sound_target_info = new sound.Sound({
      win: psychoJS.window,
      value: 'A',
      secs: (- 1),
      });
  sound_target_info.setVolume(1.0);
  sound_target_info.isPlaying = false;
  sound_target_info.isFinished = false;
  // Initialize components for Routine "Instr_6"
  Instr_6Clock = new util.Clock();
  sound_pract_trunc_2 = new sound.Sound({
      win: psychoJS.window,
      value: 'A',
      secs: (- 1),
      });
  sound_pract_trunc_2.setVolume(1.0);
  sound_pract_trunc_2.isPlaying = false;
  sound_pract_trunc_2.isFinished = false;
  text_7 = new visual.TextStim({
    win: psychoJS.window,
    name: 'text_7',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0, (- 0.3)], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -1.0 
  });
  
  // Initialize components for Routine "Instr_7"
  Instr_7Clock = new util.Clock();
  // Initialize components for Routine "feedb_Instr"
  feedb_InstrClock = new util.Clock();
  pos_image = new visual.ImageStim({
    win : psychoJS.window,
    name : 'pos_image', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.3), (- 0.1)], 
    draggable: false,
    size : [0.2, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : 0.0 
  });
  neg_image = new visual.ImageStim({
    win : psychoJS.window,
    name : 'neg_image', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.3, (- 0.1)], 
    draggable: false,
    size : [0.2, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -1.0 
  });
  Feedb_instr = new visual.TextStim({
    win: psychoJS.window,
    name: 'Feedb_instr',
    text: 'You will also receive feedback. If you quickly and accurately detect the target syllable, you will see a thumb up. Otherwise, you will see a thumb down. ',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.2], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -2.0 
  });
  
  Instr_feedb = new visual.TextStim({
    win: psychoJS.window,
    name: 'Instr_feedb',
    text: 'Please click HERE to continue',
    font: 'Arial',
    units: undefined, 
    pos: [0, (- 0.3)], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -3.0 
  });
  
  instr_feedb_click = new core.Mouse({
    win: psychoJS.window,
  });
  instr_feedb_click.mouseClock = new util.Clock();
  // Initialize components for Routine "Instr_8"
  Instr_8Clock = new util.Clock();
  text_8Instr_8_text_1 = new visual.TextStim({
    win: psychoJS.window,
    name: 'text_8Instr_8_text_1',
    text: 'Ok, now we will go through a practice trial.',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  Instr_8_text_2 = new visual.TextStim({
    win: psychoJS.window,
    name: 'Instr_8_text_2',
    text: 'Please click HERE to start',
    font: 'Open Sans',
    units: undefined, 
    pos: [0, (- 0.4)], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -1.0 
  });
  
  click_instr_8 = new core.Mouse({
    win: psychoJS.window,
  });
  click_instr_8.mouseClock = new util.Clock();
  // Initialize components for Routine "Trial"
  TrialClock = new util.Clock();
  Syllable = new sound.Sound({
      win: psychoJS.window,
      value: 'A',
      secs: (- 1),
      });
  Syllable.setVolume(1.0);
  Syllable.isPlaying = false;
  Syllable.isFinished = false;
  key_resp = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  target_syll = new visual.TextStim({
    win: psychoJS.window,
    name: 'target_syll',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0, (- 0.3)], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -2.0 
  });
  
  // Run 'Begin Experiment' code from code_6
  target_appeared = 0;
  accuracy = [0];
  is_recording = false;
  TargetClock = new util.Clock();
  ImageTimerClock = new util.Clock();
  time_image = null;
  show_image = false;
  target_pos = null;
  target_rep = null;
  resp_corr = [0, 0];
  
  feedb_image = new visual.ImageStim({
    win : psychoJS.window,
    name : 'feedb_image', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0, 0], 
    draggable: false,
    size : [0.2, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -4.0 
  });
  // Initialize components for Routine "break_loop"
  break_loopClock = new util.Clock();
  // Run 'Begin Experiment' code from break_loop_2
  msg = []
  // Initialize components for Routine "repeat_practice"
  repeat_practiceClock = new util.Clock();
  practice_message = new visual.TextStim({
    win: psychoJS.window,
    name: 'practice_message',
    text: '',
    font: 'Open Sans',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  repeat_pract_mouse = new core.Mouse({
    win: psychoJS.window,
  });
  repeat_pract_mouse.mouseClock = new util.Clock();
  repeat_practice_resp = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  practice_message_2 = new visual.TextStim({
    win: psychoJS.window,
    name: 'practice_message_2',
    text: '',
    font: 'Open Sans',
    units: undefined, 
    pos: [0, (- 0.4)], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -4.0 
  });
  
  // Initialize components for Routine "SAM_instr_loop"
  SAM_instr_loopClock = new util.Clock();
  SAM_slides = new visual.ImageStim({
    win : psychoJS.window,
    name : 'SAM_slides', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0, 0], 
    draggable: false,
    size : [1.8, 1],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : 0.0 
  });
  SAM_instr_loop_mouse = new core.Mouse({
    win: psychoJS.window,
  });
  SAM_instr_loop_mouse.mouseClock = new util.Clock();
  // Initialize components for Routine "SAM_1"
  SAM_1Clock = new util.Clock();
  text_1_SAM_2 = new visual.TextStim({
    win: psychoJS.window,
    name: 'text_1_SAM_2',
    text: 'How do you feel right now?',
    font: 'Open Sans',
    units: undefined, 
    pos: [0, 0.425], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  ValenceImg_2 = new visual.ImageStim({
    win : psychoJS.window,
    name : 'ValenceImg_2', units : undefined, 
    image : 'sam image.png', mask : undefined,
    anchor : 'center',
    ori : 0, 
    pos : [0, 0.225], 
    draggable: false,
    size : [1.05, 0.19],
    color : new util.Color([1, 1, 1]), opacity : 1,
    flipHoriz : false, flipVert : false,
    texRes : 128, interpolate : true, depth : -1.0 
  });
  text_valence_2 = new visual.TextStim({
    win: psychoJS.window,
    name: 'text_valence_2',
    text: 'Positive                                                                        Negative',
    font: 'Arial',
    units: undefined, 
    pos: [0.015, 0.075], draggable: false, height: 0.06,  wrapWidth: 2.5, ori: 0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: 1,
    depth: -2.0 
  });
  
  slider_valence = new visual.Slider({
    win: psychoJS.window, name: 'slider_valence',
    startValue: undefined,
    size: [0.81, 0.05], pos: [0, 0.075], ori: 0.0, units: psychoJS.window.units,
    labels: undefined, fontSize: 0.05, ticks: [1, 25, 50, 75, 100],
    granularity: 0.0, style: ["RATING"],
    color: new util.Color('LightGray'), markerColor: new util.Color([(- 1.0), (- 1.0), 1.0]), lineColor: new util.Color('White'), 
    opacity: undefined, fontFamily: 'Open Sans', bold: true, italic: false, depth: -3, 
    flip: false,
  });
  
  text_arousal = new visual.TextStim({
    win: psychoJS.window,
    name: 'text_arousal',
    text: 'Excited                                                                       Calm',
    font: 'Arial',
    units: undefined, 
    pos: [0.015, (- 0.3)], draggable: false, height: 0.06,  wrapWidth: 2.5, ori: 0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: 1,
    depth: -4.0 
  });
  
  slider_arousal_1 = new visual.Slider({
    win: psychoJS.window, name: 'slider_arousal_1',
    startValue: undefined,
    size: [0.81, 0.05], pos: [0, (- 0.3)], ori: 0.0, units: psychoJS.window.units,
    labels: undefined, fontSize: 0.05, ticks: [1, 25, 50, 75, 100],
    granularity: 0.0, style: ["RATING"],
    color: new util.Color('LightGray'), markerColor: new util.Color([0.0824, (- 0.6627), 0.7725]), lineColor: new util.Color('White'), 
    opacity: undefined, fontFamily: 'Open Sans', bold: true, italic: false, depth: -5, 
    flip: false,
  });
  
  SAM1_mouse_2 = new core.Mouse({
    win: psychoJS.window,
  });
  SAM1_mouse_2.mouseClock = new util.Clock();
  text_continue_2 = new visual.TextStim({
    win: psychoJS.window,
    name: 'text_continue_2',
    text: 'Click HERE to continue',
    font: 'Arial',
    units: undefined, 
    pos: [0, (- 0.425)], draggable: false, height: 0.06,  wrapWidth: 2, ori: 0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: 1,
    depth: -7.0 
  });
  
  arousal_image = new visual.ImageStim({
    win : psychoJS.window,
    name : 'arousal_image', units : undefined, 
    image : 'sam arousal.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0, (- 0.15)], 
    draggable: false,
    size : [1.05, 0.19],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -8.0 
  });
  // Run 'Begin Experiment' code from code_9
  responded_slider_valence = false;
  responded_mouse_valence = false;
  responded_slider_arousal = false;
  responded_mouse_arousal = false;
  
  // Initialize components for Routine "repeat_instruction"
  repeat_instructionClock = new util.Clock();
  rep_instr_text = new visual.TextStim({
    win: psychoJS.window,
    name: 'rep_instr_text',
    text: 'Please repeat the instructions with your own words to the experimenter\nand click HERE when you are ready to start with some the task',
    font: 'Open Sans',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  repeat_instr_mouse = new core.Mouse({
    win: psychoJS.window,
  });
  repeat_instr_mouse.mouseClock = new util.Clock();
  // Initialize components for Routine "pre_start"
  pre_startClock = new util.Clock();
  pre_start_text = new visual.TextStim({
    win: psychoJS.window,
    name: 'pre_start_text',
    text: 'The task will start now...',
    font: 'Open Sans',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  // Initialize components for Routine "SAM"
  SAMClock = new util.Clock();
  text_1_SAM_practice = new visual.TextStim({
    win: psychoJS.window,
    name: 'text_1_SAM_practice',
    text: 'How do you feel right now?',
    font: 'Open Sans',
    units: undefined, 
    pos: [0, 0.425], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  ValenceImg_practice = new visual.ImageStim({
    win : psychoJS.window,
    name : 'ValenceImg_practice', units : undefined, 
    image : 'sam image.png', mask : undefined,
    anchor : 'center',
    ori : 0, 
    pos : [0, 0.225], 
    draggable: false,
    size : [1.05, 0.19],
    color : new util.Color([1, 1, 1]), opacity : 1,
    flipHoriz : false, flipVert : false,
    texRes : 128, interpolate : true, depth : -1.0 
  });
  text_valence_practice = new visual.TextStim({
    win: psychoJS.window,
    name: 'text_valence_practice',
    text: 'Positive                                                                        Negative',
    font: 'Arial',
    units: undefined, 
    pos: [0.015, 0.075], draggable: false, height: 0.06,  wrapWidth: 2.5, ori: 0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: 1,
    depth: -2.0 
  });
  
  slider_valence_2 = new visual.Slider({
    win: psychoJS.window, name: 'slider_valence_2',
    startValue: undefined,
    size: [0.81, 0.05], pos: [0, 0.075], ori: 0.0, units: psychoJS.window.units,
    labels: undefined, fontSize: 0.05, ticks: [1, 25, 50, 75, 100],
    granularity: 0.0, style: ["RATING"],
    color: new util.Color('LightGray'), markerColor: new util.Color([(- 1.0), (- 1.0), 1.0]), lineColor: new util.Color('White'), 
    opacity: undefined, fontFamily: 'Open Sans', bold: true, italic: false, depth: -3, 
    flip: false,
  });
  
  text_arousal_practice = new visual.TextStim({
    win: psychoJS.window,
    name: 'text_arousal_practice',
    text: 'Excited                                                                       Calm',
    font: 'Arial',
    units: undefined, 
    pos: [0.015, (- 0.3)], draggable: false, height: 0.06,  wrapWidth: 2.5, ori: 0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: 1,
    depth: -4.0 
  });
  
  slider_arousal = new visual.Slider({
    win: psychoJS.window, name: 'slider_arousal',
    startValue: undefined,
    size: [0.81, 0.05], pos: [0, (- 0.3)], ori: 0.0, units: psychoJS.window.units,
    labels: undefined, fontSize: 0.05, ticks: [1, 25, 50, 75, 100],
    granularity: 0.0, style: ["RATING"],
    color: new util.Color('LightGray'), markerColor: new util.Color([0.0824, (- 0.6627), 0.7725]), lineColor: new util.Color('White'), 
    opacity: undefined, fontFamily: 'Open Sans', bold: true, italic: false, depth: -5, 
    flip: false,
  });
  
  SAM_mouse = new core.Mouse({
    win: psychoJS.window,
  });
  SAM_mouse.mouseClock = new util.Clock();
  text_continue_practice = new visual.TextStim({
    win: psychoJS.window,
    name: 'text_continue_practice',
    text: 'Click HERE to continue',
    font: 'Arial',
    units: undefined, 
    pos: [0, (- 0.425)], draggable: false, height: 0.06,  wrapWidth: 2, ori: 0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: 1,
    depth: -7.0 
  });
  
  arousal_image_practice = new visual.ImageStim({
    win : psychoJS.window,
    name : 'arousal_image_practice', units : undefined, 
    image : 'sam arousal.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0, (- 0.15)], 
    draggable: false,
    size : [1.05, 0.19],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -8.0 
  });
  // Run 'Begin Experiment' code from code_10
  responded_slider_valence = false;
  responded_mouse_valence = false;
  responded_slider_arousal = false;
  responded_mouse_arousal = false;
  
  // Initialize components for Routine "Cont_or_break"
  Cont_or_breakClock = new util.Clock();
  Instr_cont_break = new visual.TextStim({
    win: psychoJS.window,
    name: 'Instr_cont_break',
    text: 'You will now continue with another stream of syllables. \n\nPlease take a break if you have to and click HERE when you are ready to start',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  Instr_cont_break_click = new core.Mouse({
    win: psychoJS.window,
  });
  Instr_cont_break_click.mouseClock = new util.Clock();
  // Initialize components for Routine "Motivation_quest"
  Motivation_questClock = new util.Clock();
  Mot_q = new visual.TextStim({
    win: psychoJS.window,
    name: 'Mot_q',
    text: 'Thanks for doing the task!\n\nCould you indicate how motivated were you at doing the task, \n\n1 = No Motivated at all and      \n5 = Very Motivated',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.3], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  slider = new visual.Slider({
    win: psychoJS.window, name: 'slider',
    startValue: undefined,
    size: [1.0, 0.1], pos: [0, 0], ori: 0.0, units: psychoJS.window.units,
    labels: [1, 2, 3, 4, 5], fontSize: 0.05, ticks: [1, 2, 3, 4, 5],
    granularity: 0.0, style: ["RATING"],
    color: new util.Color('LightGray'), markerColor: new util.Color('Red'), lineColor: new util.Color('White'), 
    opacity: undefined, fontFamily: 'Open Sans', bold: true, italic: false, depth: -1, 
    flip: false,
  });
  
  PleaseclickHERE = new visual.TextStim({
    win: psychoJS.window,
    name: 'PleaseclickHERE',
    text: 'Please click HERE to continue',
    font: 'Arial',
    units: undefined, 
    pos: [0, (- 0.4)], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -2.0 
  });
  
  mouse_3 = new core.Mouse({
    win: psychoJS.window,
  });
  mouse_3.mouseClock = new util.Clock();
  // Initialize components for Routine "thanks_3"
  thanks_3Clock = new util.Clock();
  thank_you = new visual.TextStim({
    win: psychoJS.window,
    name: 'thank_you',
    text: 'Thank you for completing the task!\n\nPlease refer to the experimenter.\n\nPlease press HERE to continue',
    font: 'Open Sans',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  mouse_thanks = new core.Mouse({
    win: psychoJS.window,
  });
  mouse_thanks.mouseClock = new util.Clock();
  // Initialize components for Routine "end_routine"
  end_routineClock = new util.Clock();
  end_message = new visual.TextStim({
    win: psychoJS.window,
    name: 'end_message',
    text: 'Thanks for participating in this study!\n\nAfter the experiment ends, please do not close the window immediately, but wait for the message that it is okay to close it. \n\nPlease press HERE to end the experiment',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  end_message_click = new core.Mouse({
    win: psychoJS.window,
  });
  end_message_click.mouseClock = new util.Clock();
  // Create some handy timers
  globalClock = new util.Clock();  // to track the time since experiment started
  routineTimer = new util.CountdownTimer();  // to track time remaining of each (non-slip) routine
  
  return Scheduler.Event.NEXT;
}


var t;
var frameN;
var continueRoutine;
var routineForceEnded;
var IntroMaxDurationReached;
var IntroMaxDuration;
var IntroComponents;
function IntroRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'Intro' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    IntroClock.reset();
    routineTimer.reset();
    IntroMaxDurationReached = false;
    // update component parameters for each repeat
    psychoJS.experiment.addData('Intro.started', globalClock.getTime());
    IntroMaxDuration = null
    // keep track of which components have finished
    IntroComponents = [];
    
    IntroComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function IntroRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'Intro' ---
    // get current time
    t = IntroClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    IntroComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function IntroRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'Intro' ---
    IntroComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    psychoJS.experiment.addData('Intro.stopped', globalClock.getTime());
    // the Routine "Intro" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var Welcome_messageMaxDurationReached;
var gotValidClick;
var Welcome_messageMaxDuration;
var Welcome_messageComponents;
function Welcome_messageRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'Welcome_message' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    Welcome_messageClock.reset();
    routineTimer.reset();
    Welcome_messageMaxDurationReached = false;
    // update component parameters for each repeat
    // setup some python lists for storing info about the mouse
    // current position of the mouse:
    mouse.x = [];
    mouse.y = [];
    mouse.leftButton = [];
    mouse.midButton = [];
    mouse.rightButton = [];
    mouse.time = [];
    gotValidClick = false; // until a click is received
    psychoJS.experiment.addData('Welcome_message.started', globalClock.getTime());
    Welcome_messageMaxDuration = null
    // keep track of which components have finished
    Welcome_messageComponents = [];
    Welcome_messageComponents.push(image);
    Welcome_messageComponents.push(text_5);
    Welcome_messageComponents.push(mouse);
    
    Welcome_messageComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


var prevButtonState;
var _mouseButtons;
var _mouseXYs;
function Welcome_messageRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'Welcome_message' ---
    // get current time
    t = Welcome_messageClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *image* updates
    if (t >= 0.0 && image.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      image.tStart = t;  // (not accounting for frame time here)
      image.frameNStart = frameN;  // exact frame index
      
      image.setAutoDraw(true);
    }
    
    
    // if image is active this frame...
    if (image.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *text_5* updates
    if (t >= 0.0 && text_5.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      text_5.tStart = t;  // (not accounting for frame time here)
      text_5.frameNStart = frameN;  // exact frame index
      
      text_5.setAutoDraw(true);
    }
    
    
    // if text_5 is active this frame...
    if (text_5.status === PsychoJS.Status.STARTED) {
    }
    
    // *mouse* updates
    if (t >= 0.0 && mouse.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      mouse.tStart = t;  // (not accounting for frame time here)
      mouse.frameNStart = frameN;  // exact frame index
      
      mouse.status = PsychoJS.Status.STARTED;
      mouse.mouseClock.reset();
      prevButtonState = mouse.getPressed();  // if button is down already this ISN'T a new click
    }
    
    // if mouse is active this frame...
    if (mouse.status === PsychoJS.Status.STARTED) {
      _mouseButtons = mouse.getPressed();
      if (!_mouseButtons.every( (e,i,) => (e == prevButtonState[i]) )) { // button state changed?
        prevButtonState = _mouseButtons;
        if (_mouseButtons.reduce( (e, acc) => (e+acc) ) > 0) { // state changed to a new click
          _mouseXYs = mouse.getPos();
          mouse.x.push(_mouseXYs[0]);
          mouse.y.push(_mouseXYs[1]);
          mouse.leftButton.push(_mouseButtons[0]);
          mouse.midButton.push(_mouseButtons[1]);
          mouse.rightButton.push(_mouseButtons[2]);
          mouse.time.push(mouse.mouseClock.getTime());
          // end routine on response
          continueRoutine = false;
        }
      }
    }
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    Welcome_messageComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function Welcome_messageRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'Welcome_message' ---
    Welcome_messageComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    psychoJS.experiment.addData('Welcome_message.stopped', globalClock.getTime());
    // store data for psychoJS.experiment (ExperimentHandler)
    psychoJS.experiment.addData('mouse.x', mouse.x);
    psychoJS.experiment.addData('mouse.y', mouse.y);
    psychoJS.experiment.addData('mouse.leftButton', mouse.leftButton);
    psychoJS.experiment.addData('mouse.midButton', mouse.midButton);
    psychoJS.experiment.addData('mouse.rightButton', mouse.rightButton);
    psychoJS.experiment.addData('mouse.time', mouse.time);
    
    // the Routine "Welcome_message" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var Instr_1MaxDurationReached;
var _key_resp_inst_allKeys;
var Instr_1MaxDuration;
var Instr_1Components;
function Instr_1RoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'Instr_1' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    Instr_1Clock.reset();
    routineTimer.reset();
    Instr_1MaxDurationReached = false;
    // update component parameters for each repeat
    key_resp_inst.keys = undefined;
    key_resp_inst.rt = undefined;
    _key_resp_inst_allKeys = [];
    // setup some python lists for storing info about the Instr_1_click
    // current position of the mouse:
    Instr_1_click.x = [];
    Instr_1_click.y = [];
    Instr_1_click.leftButton = [];
    Instr_1_click.midButton = [];
    Instr_1_click.rightButton = [];
    Instr_1_click.time = [];
    Instr_1_click.clicked_name = [];
    gotValidClick = false; // until a click is received
    psychoJS.experiment.addData('Instr_1.started', globalClock.getTime());
    Instr_1MaxDuration = null
    // keep track of which components have finished
    Instr_1Components = [];
    Instr_1Components.push(Instr_text_1);
    Instr_1Components.push(key_resp_inst);
    Instr_1Components.push(Instr_text_2);
    Instr_1Components.push(Instr_1_click);
    
    Instr_1Components.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function Instr_1RoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'Instr_1' ---
    // get current time
    t = Instr_1Clock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *Instr_text_1* updates
    if (t >= 0.0 && Instr_text_1.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      Instr_text_1.tStart = t;  // (not accounting for frame time here)
      Instr_text_1.frameNStart = frameN;  // exact frame index
      
      Instr_text_1.setAutoDraw(true);
    }
    
    
    // if Instr_text_1 is active this frame...
    if (Instr_text_1.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *key_resp_inst* updates
    if (t >= 0.0 && key_resp_inst.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      key_resp_inst.tStart = t;  // (not accounting for frame time here)
      key_resp_inst.frameNStart = frameN;  // exact frame index
      
      // keyboard checking is just starting
      psychoJS.window.callOnFlip(function() { key_resp_inst.clock.reset(); });  // t=0 on next screen flip
      psychoJS.window.callOnFlip(function() { key_resp_inst.start(); }); // start on screen flip
      psychoJS.window.callOnFlip(function() { key_resp_inst.clearEvents(); });
    }
    
    // if key_resp_inst is active this frame...
    if (key_resp_inst.status === PsychoJS.Status.STARTED) {
      let theseKeys = key_resp_inst.getKeys({keyList: 'space', waitRelease: false});
      _key_resp_inst_allKeys = _key_resp_inst_allKeys.concat(theseKeys);
      if (_key_resp_inst_allKeys.length > 0) {
        key_resp_inst.keys = _key_resp_inst_allKeys[_key_resp_inst_allKeys.length - 1].name;  // just the last key pressed
        key_resp_inst.rt = _key_resp_inst_allKeys[_key_resp_inst_allKeys.length - 1].rt;
        key_resp_inst.duration = _key_resp_inst_allKeys[_key_resp_inst_allKeys.length - 1].duration;
        // a response ends the routine
        continueRoutine = false;
      }
    }
    
    
    // *Instr_text_2* updates
    if (t >= 0.0 && Instr_text_2.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      Instr_text_2.tStart = t;  // (not accounting for frame time here)
      Instr_text_2.frameNStart = frameN;  // exact frame index
      
      Instr_text_2.setAutoDraw(true);
    }
    
    
    // if Instr_text_2 is active this frame...
    if (Instr_text_2.status === PsychoJS.Status.STARTED) {
    }
    
    // *Instr_1_click* updates
    if (t >= 0.0 && Instr_1_click.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      Instr_1_click.tStart = t;  // (not accounting for frame time here)
      Instr_1_click.frameNStart = frameN;  // exact frame index
      
      Instr_1_click.status = PsychoJS.Status.STARTED;
      Instr_1_click.mouseClock.reset();
      prevButtonState = Instr_1_click.getPressed();  // if button is down already this ISN'T a new click
    }
    
    // if Instr_1_click is active this frame...
    if (Instr_1_click.status === PsychoJS.Status.STARTED) {
      _mouseButtons = Instr_1_click.getPressed();
      if (!_mouseButtons.every( (e,i,) => (e == prevButtonState[i]) )) { // button state changed?
        prevButtonState = _mouseButtons;
        if (_mouseButtons.reduce( (e, acc) => (e+acc) ) > 0) { // state changed to a new click
          // check if the mouse was inside our 'clickable' objects
          gotValidClick = false;
          Instr_1_click.clickableObjects = eval(Instr_text_2)
          ;// make sure the mouse's clickable objects are an array
          if (!Array.isArray(Instr_1_click.clickableObjects)) {
              Instr_1_click.clickableObjects = [Instr_1_click.clickableObjects];
          }
          // iterate through clickable objects and check each
          for (const obj of Instr_1_click.clickableObjects) {
              if (obj.contains(Instr_1_click)) {
                  gotValidClick = true;
                  Instr_1_click.clicked_name.push(obj.name);
              }
          }
          if (!gotValidClick) {
              Instr_1_click.clicked_name.push(null);
          }
          _mouseXYs = Instr_1_click.getPos();
          Instr_1_click.x.push(_mouseXYs[0]);
          Instr_1_click.y.push(_mouseXYs[1]);
          Instr_1_click.leftButton.push(_mouseButtons[0]);
          Instr_1_click.midButton.push(_mouseButtons[1]);
          Instr_1_click.rightButton.push(_mouseButtons[2]);
          Instr_1_click.time.push(Instr_1_click.mouseClock.getTime());
          if (gotValidClick === true) { // end routine on response
            continueRoutine = false;
          }
        }
      }
    }
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    Instr_1Components.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function Instr_1RoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'Instr_1' ---
    Instr_1Components.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    psychoJS.experiment.addData('Instr_1.stopped', globalClock.getTime());
    // update the trial handler
    if (currentLoop instanceof MultiStairHandler) {
      currentLoop.addResponse(key_resp_inst.corr, level);
    }
    psychoJS.experiment.addData('key_resp_inst.keys', key_resp_inst.keys);
    if (typeof key_resp_inst.keys !== 'undefined') {  // we had a response
        psychoJS.experiment.addData('key_resp_inst.rt', key_resp_inst.rt);
        psychoJS.experiment.addData('key_resp_inst.duration', key_resp_inst.duration);
        routineTimer.reset();
        }
    
    key_resp_inst.stop();
    // store data for psychoJS.experiment (ExperimentHandler)
    psychoJS.experiment.addData('Instr_1_click.x', Instr_1_click.x);
    psychoJS.experiment.addData('Instr_1_click.y', Instr_1_click.y);
    psychoJS.experiment.addData('Instr_1_click.leftButton', Instr_1_click.leftButton);
    psychoJS.experiment.addData('Instr_1_click.midButton', Instr_1_click.midButton);
    psychoJS.experiment.addData('Instr_1_click.rightButton', Instr_1_click.rightButton);
    psychoJS.experiment.addData('Instr_1_click.time', Instr_1_click.time);
    psychoJS.experiment.addData('Instr_1_click.clicked_name', Instr_1_click.clicked_name);
    
    // the Routine "Instr_1" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var Instr_2MaxDurationReached;
var Instr_2MaxDuration;
var Instr_2Components;
function Instr_2RoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'Instr_2' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    Instr_2Clock.reset();
    routineTimer.reset();
    Instr_2MaxDurationReached = false;
    // update component parameters for each repeat
    sample_sound.isFinished = false;
    sample_sound.setValue('sel_sounds/male/be.mp3');
    sample_sound.setVolume(1.0);
    // setup some python lists for storing info about the Instr_2_click
    // current position of the mouse:
    Instr_2_click.x = [];
    Instr_2_click.y = [];
    Instr_2_click.leftButton = [];
    Instr_2_click.midButton = [];
    Instr_2_click.rightButton = [];
    Instr_2_click.time = [];
    Instr_2_click.clicked_name = [];
    gotValidClick = false; // until a click is received
    psychoJS.experiment.addData('Instr_2.started', globalClock.getTime());
    Instr_2MaxDuration = null
    // keep track of which components have finished
    Instr_2Components = [];
    Instr_2Components.push(Instr_2_text_1);
    Instr_2Components.push(sample_sound);
    Instr_2Components.push(Instr_2_text_2);
    Instr_2Components.push(Instr_2_click);
    
    Instr_2Components.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function Instr_2RoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'Instr_2' ---
    // get current time
    t = Instr_2Clock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *Instr_2_text_1* updates
    if (t >= 0.0 && Instr_2_text_1.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      Instr_2_text_1.tStart = t;  // (not accounting for frame time here)
      Instr_2_text_1.frameNStart = frameN;  // exact frame index
      
      Instr_2_text_1.setAutoDraw(true);
    }
    
    
    // if Instr_2_text_1 is active this frame...
    if (Instr_2_text_1.status === PsychoJS.Status.STARTED) {
    }
    
    if (sample_sound.status === STARTED) {
        sample_sound.isPlaying = true;
        if (t >= (sample_sound.getDuration() + sample_sound.tStart)) {
            sample_sound.isFinished = true;
        }
    }
    // start/stop sample_sound
    if (t >= 1 && sample_sound.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      sample_sound.tStart = t;  // (not accounting for frame time here)
      sample_sound.frameNStart = frameN;  // exact frame index
      
      psychoJS.window.callOnFlip(function(){ sample_sound.play(); });  // screen flip
      sample_sound.status = PsychoJS.Status.STARTED;
    }
    if (sample_sound.status === PsychoJS.Status.STARTED && Boolean(false) || sample_sound.isFinished) {
      // keep track of stop time/frame for later
      sample_sound.tStop = t;  // not accounting for scr refresh
      sample_sound.frameNStop = frameN;  // exact frame index
      // update status
      sample_sound.status = PsychoJS.Status.FINISHED;
      // stop playback
      sample_sound.stop();
    }
    
    // *Instr_2_text_2* updates
    if (t >= 2 && Instr_2_text_2.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      Instr_2_text_2.tStart = t;  // (not accounting for frame time here)
      Instr_2_text_2.frameNStart = frameN;  // exact frame index
      
      Instr_2_text_2.setAutoDraw(true);
    }
    
    
    // if Instr_2_text_2 is active this frame...
    if (Instr_2_text_2.status === PsychoJS.Status.STARTED) {
    }
    
    // *Instr_2_click* updates
    if (t >= 2 && Instr_2_click.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      Instr_2_click.tStart = t;  // (not accounting for frame time here)
      Instr_2_click.frameNStart = frameN;  // exact frame index
      
      Instr_2_click.status = PsychoJS.Status.STARTED;
      Instr_2_click.mouseClock.reset();
      prevButtonState = Instr_2_click.getPressed();  // if button is down already this ISN'T a new click
    }
    
    // if Instr_2_click is active this frame...
    if (Instr_2_click.status === PsychoJS.Status.STARTED) {
      _mouseButtons = Instr_2_click.getPressed();
      if (!_mouseButtons.every( (e,i,) => (e == prevButtonState[i]) )) { // button state changed?
        prevButtonState = _mouseButtons;
        if (_mouseButtons.reduce( (e, acc) => (e+acc) ) > 0) { // state changed to a new click
          // check if the mouse was inside our 'clickable' objects
          gotValidClick = false;
          Instr_2_click.clickableObjects = eval(Instr_2_text_2)
          ;// make sure the mouse's clickable objects are an array
          if (!Array.isArray(Instr_2_click.clickableObjects)) {
              Instr_2_click.clickableObjects = [Instr_2_click.clickableObjects];
          }
          // iterate through clickable objects and check each
          for (const obj of Instr_2_click.clickableObjects) {
              if (obj.contains(Instr_2_click)) {
                  gotValidClick = true;
                  Instr_2_click.clicked_name.push(obj.name);
              }
          }
          if (!gotValidClick) {
              Instr_2_click.clicked_name.push(null);
          }
          _mouseXYs = Instr_2_click.getPos();
          Instr_2_click.x.push(_mouseXYs[0]);
          Instr_2_click.y.push(_mouseXYs[1]);
          Instr_2_click.leftButton.push(_mouseButtons[0]);
          Instr_2_click.midButton.push(_mouseButtons[1]);
          Instr_2_click.rightButton.push(_mouseButtons[2]);
          Instr_2_click.time.push(Instr_2_click.mouseClock.getTime());
          if (gotValidClick === true) { // end routine on response
            continueRoutine = false;
          }
        }
      }
    }
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    Instr_2Components.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function Instr_2RoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'Instr_2' ---
    Instr_2Components.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    psychoJS.experiment.addData('Instr_2.stopped', globalClock.getTime());
    sample_sound.stop();  // ensure sound has stopped at end of Routine
    // store data for psychoJS.experiment (ExperimentHandler)
    psychoJS.experiment.addData('Instr_2_click.x', Instr_2_click.x);
    psychoJS.experiment.addData('Instr_2_click.y', Instr_2_click.y);
    psychoJS.experiment.addData('Instr_2_click.leftButton', Instr_2_click.leftButton);
    psychoJS.experiment.addData('Instr_2_click.midButton', Instr_2_click.midButton);
    psychoJS.experiment.addData('Instr_2_click.rightButton', Instr_2_click.rightButton);
    psychoJS.experiment.addData('Instr_2_click.time', Instr_2_click.time);
    psychoJS.experiment.addData('Instr_2_click.clicked_name', Instr_2_click.clicked_name);
    
    // the Routine "Instr_2" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var Instr_3MaxDurationReached;
var Instr_3MaxDuration;
var Instr_3Components;
function Instr_3RoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'Instr_3' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    Instr_3Clock.reset(routineTimer.getTime());
    routineTimer.add(2.000000);
    Instr_3MaxDurationReached = false;
    // update component parameters for each repeat
    psychoJS.experiment.addData('Instr_3.started', globalClock.getTime());
    Instr_3MaxDuration = null
    // keep track of which components have finished
    Instr_3Components = [];
    Instr_3Components.push(text_3);
    
    Instr_3Components.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


var frameRemains;
function Instr_3RoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'Instr_3' ---
    // get current time
    t = Instr_3Clock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *text_3* updates
    if (t >= 0.0 && text_3.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      text_3.tStart = t;  // (not accounting for frame time here)
      text_3.frameNStart = frameN;  // exact frame index
      
      text_3.setAutoDraw(true);
    }
    
    
    // if text_3 is active this frame...
    if (text_3.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 2 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (text_3.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      text_3.tStop = t;  // not accounting for scr refresh
      text_3.frameNStop = frameN;  // exact frame index
      // update status
      text_3.status = PsychoJS.Status.FINISHED;
      text_3.setAutoDraw(false);
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    Instr_3Components.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine && routineTimer.getTime() > 0) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function Instr_3RoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'Instr_3' ---
    Instr_3Components.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    psychoJS.experiment.addData('Instr_3.stopped', globalClock.getTime());
    if (routineForceEnded) {
        routineTimer.reset();} else if (Instr_3MaxDurationReached) {
        Instr_3Clock.add(Instr_3MaxDuration);
    } else {
        Instr_3Clock.add(2.000000);
    }
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var Instr_loop;
function Instr_loopLoopBegin(Instr_loopLoopScheduler, snapshot) {
  return async function() {
    TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
    
    // set up handler to look after randomisation of conditions etc
    Instr_loop = new TrialHandler({
      psychoJS: psychoJS,
      nReps: 1, method: TrialHandler.Method.SEQUENTIAL,
      extraInfo: expInfo, originPath: undefined,
      trialList: practice_stream_trunc,
      seed: undefined, name: 'Instr_loop'
    });
    psychoJS.experiment.addLoop(Instr_loop); // add the loop to the experiment
    currentLoop = Instr_loop;  // we're now the current loop
    
    // Schedule all the trials in the trialList:
    Instr_loop.forEach(function() {
      snapshot = Instr_loop.getSnapshot();
    
      Instr_loopLoopScheduler.add(importConditions(snapshot));
      Instr_loopLoopScheduler.add(Instr_4RoutineBegin(snapshot));
      Instr_loopLoopScheduler.add(Instr_4RoutineEachFrame());
      Instr_loopLoopScheduler.add(Instr_4RoutineEnd(snapshot));
      Instr_loopLoopScheduler.add(Instr_loopLoopEndIteration(Instr_loopLoopScheduler, snapshot));
    });
    
    return Scheduler.Event.NEXT;
  }
}


async function Instr_loopLoopEnd() {
  // terminate loop
  psychoJS.experiment.removeLoop(Instr_loop);
  // update the current loop from the ExperimentHandler
  if (psychoJS.experiment._unfinishedLoops.length>0)
    currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
  else
    currentLoop = psychoJS.experiment;  // so we use addData from the experiment
  return Scheduler.Event.NEXT;
}


function Instr_loopLoopEndIteration(scheduler, snapshot) {
  // ------Prepare for next entry------
  return async function () {
    if (typeof snapshot !== 'undefined') {
      // ------Check if user ended loop early------
      if (snapshot.finished) {
        // Check for and save orphaned data
        if (psychoJS.experiment.isEntryEmpty()) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        scheduler.stop();
      } else {
        psychoJS.experiment.nextEntry(snapshot);
      }
    return Scheduler.Event.NEXT;
    }
  };
}


var Instr_loop_2;
function Instr_loop_2LoopBegin(Instr_loop_2LoopScheduler, snapshot) {
  return async function() {
    TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
    
    // set up handler to look after randomisation of conditions etc
    Instr_loop_2 = new TrialHandler({
      psychoJS: psychoJS,
      nReps: 1, method: TrialHandler.Method.SEQUENTIAL,
      extraInfo: expInfo, originPath: undefined,
      trialList: practice_stream_trunc,
      seed: undefined, name: 'Instr_loop_2'
    });
    psychoJS.experiment.addLoop(Instr_loop_2); // add the loop to the experiment
    currentLoop = Instr_loop_2;  // we're now the current loop
    
    // Schedule all the trials in the trialList:
    Instr_loop_2.forEach(function() {
      snapshot = Instr_loop_2.getSnapshot();
    
      Instr_loop_2LoopScheduler.add(importConditions(snapshot));
      Instr_loop_2LoopScheduler.add(go_routineRoutineBegin(snapshot));
      Instr_loop_2LoopScheduler.add(go_routineRoutineEachFrame());
      Instr_loop_2LoopScheduler.add(go_routineRoutineEnd(snapshot));
      const trials_2LoopScheduler = new Scheduler(psychoJS);
      Instr_loop_2LoopScheduler.add(trials_2LoopBegin(trials_2LoopScheduler, snapshot));
      Instr_loop_2LoopScheduler.add(trials_2LoopScheduler);
      Instr_loop_2LoopScheduler.add(trials_2LoopEnd);
      Instr_loop_2LoopScheduler.add(Instr_6RoutineBegin(snapshot));
      Instr_loop_2LoopScheduler.add(Instr_6RoutineEachFrame());
      Instr_loop_2LoopScheduler.add(Instr_6RoutineEnd(snapshot));
      Instr_loop_2LoopScheduler.add(Instr_loop_2LoopEndIteration(Instr_loop_2LoopScheduler, snapshot));
    });
    
    return Scheduler.Event.NEXT;
  }
}


var trials_2;
function trials_2LoopBegin(trials_2LoopScheduler, snapshot) {
  return async function() {
    TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
    
    // set up handler to look after randomisation of conditions etc
    trials_2 = new TrialHandler({
      psychoJS: psychoJS,
      nReps: go_target, method: TrialHandler.Method.SEQUENTIAL,
      extraInfo: expInfo, originPath: undefined,
      trialList: undefined,
      seed: undefined, name: 'trials_2'
    });
    psychoJS.experiment.addLoop(trials_2); // add the loop to the experiment
    currentLoop = trials_2;  // we're now the current loop
    
    // Schedule all the trials in the trialList:
    trials_2.forEach(function() {
      snapshot = trials_2.getSnapshot();
    
      trials_2LoopScheduler.add(importConditions(snapshot));
      trials_2LoopScheduler.add(Target_infoRoutineBegin(snapshot));
      trials_2LoopScheduler.add(Target_infoRoutineEachFrame());
      trials_2LoopScheduler.add(Target_infoRoutineEnd(snapshot));
      trials_2LoopScheduler.add(trials_2LoopEndIteration(trials_2LoopScheduler, snapshot));
    });
    
    return Scheduler.Event.NEXT;
  }
}


async function trials_2LoopEnd() {
  // terminate loop
  psychoJS.experiment.removeLoop(trials_2);
  // update the current loop from the ExperimentHandler
  if (psychoJS.experiment._unfinishedLoops.length>0)
    currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
  else
    currentLoop = psychoJS.experiment;  // so we use addData from the experiment
  return Scheduler.Event.NEXT;
}


function trials_2LoopEndIteration(scheduler, snapshot) {
  // ------Prepare for next entry------
  return async function () {
    if (typeof snapshot !== 'undefined') {
      // ------Check if user ended loop early------
      if (snapshot.finished) {
        // Check for and save orphaned data
        if (psychoJS.experiment.isEntryEmpty()) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        scheduler.stop();
      } else {
        psychoJS.experiment.nextEntry(snapshot);
      }
    return Scheduler.Event.NEXT;
    }
  };
}


async function Instr_loop_2LoopEnd() {
  // terminate loop
  psychoJS.experiment.removeLoop(Instr_loop_2);
  // update the current loop from the ExperimentHandler
  if (psychoJS.experiment._unfinishedLoops.length>0)
    currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
  else
    currentLoop = psychoJS.experiment;  // so we use addData from the experiment
  return Scheduler.Event.NEXT;
}


function Instr_loop_2LoopEndIteration(scheduler, snapshot) {
  // ------Prepare for next entry------
  return async function () {
    if (typeof snapshot !== 'undefined') {
      // ------Check if user ended loop early------
      if (snapshot.finished) {
        // Check for and save orphaned data
        if (psychoJS.experiment.isEntryEmpty()) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        scheduler.stop();
      } else {
        psychoJS.experiment.nextEntry(snapshot);
      }
    return Scheduler.Event.NEXT;
    }
  };
}


var Feedb_instr_loop;
function Feedb_instr_loopLoopBegin(Feedb_instr_loopLoopScheduler, snapshot) {
  return async function() {
    TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
    
    // set up handler to look after randomisation of conditions etc
    Feedb_instr_loop = new TrialHandler({
      psychoJS: psychoJS,
      nReps: feedb_instr_go, method: TrialHandler.Method.RANDOM,
      extraInfo: expInfo, originPath: undefined,
      trialList: undefined,
      seed: undefined, name: 'Feedb_instr_loop'
    });
    psychoJS.experiment.addLoop(Feedb_instr_loop); // add the loop to the experiment
    currentLoop = Feedb_instr_loop;  // we're now the current loop
    
    // Schedule all the trials in the trialList:
    Feedb_instr_loop.forEach(function() {
      snapshot = Feedb_instr_loop.getSnapshot();
    
      Feedb_instr_loopLoopScheduler.add(importConditions(snapshot));
      Feedb_instr_loopLoopScheduler.add(feedb_InstrRoutineBegin(snapshot));
      Feedb_instr_loopLoopScheduler.add(feedb_InstrRoutineEachFrame());
      Feedb_instr_loopLoopScheduler.add(feedb_InstrRoutineEnd(snapshot));
      Feedb_instr_loopLoopScheduler.add(Feedb_instr_loopLoopEndIteration(Feedb_instr_loopLoopScheduler, snapshot));
    });
    
    return Scheduler.Event.NEXT;
  }
}


async function Feedb_instr_loopLoopEnd() {
  // terminate loop
  psychoJS.experiment.removeLoop(Feedb_instr_loop);
  // update the current loop from the ExperimentHandler
  if (psychoJS.experiment._unfinishedLoops.length>0)
    currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
  else
    currentLoop = psychoJS.experiment;  // so we use addData from the experiment
  return Scheduler.Event.NEXT;
}


function Feedb_instr_loopLoopEndIteration(scheduler, snapshot) {
  // ------Prepare for next entry------
  return async function () {
    if (typeof snapshot !== 'undefined') {
      // ------Check if user ended loop early------
      if (snapshot.finished) {
        // Check for and save orphaned data
        if (psychoJS.experiment.isEntryEmpty()) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        scheduler.stop();
      } else {
        psychoJS.experiment.nextEntry(snapshot);
      }
    return Scheduler.Event.NEXT;
    }
  };
}


var repeat_practice_loop;
function repeat_practice_loopLoopBegin(repeat_practice_loopLoopScheduler, snapshot) {
  return async function() {
    TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
    
    // set up handler to look after randomisation of conditions etc
    repeat_practice_loop = new TrialHandler({
      psychoJS: psychoJS,
      nReps: 99, method: TrialHandler.Method.SEQUENTIAL,
      extraInfo: expInfo, originPath: undefined,
      trialList: undefined,
      seed: undefined, name: 'repeat_practice_loop'
    });
    psychoJS.experiment.addLoop(repeat_practice_loop); // add the loop to the experiment
    currentLoop = repeat_practice_loop;  // we're now the current loop
    
    // Schedule all the trials in the trialList:
    repeat_practice_loop.forEach(function() {
      snapshot = repeat_practice_loop.getSnapshot();
    
      repeat_practice_loopLoopScheduler.add(importConditions(snapshot));
      const practice_loopLoopScheduler = new Scheduler(psychoJS);
      repeat_practice_loopLoopScheduler.add(practice_loopLoopBegin(practice_loopLoopScheduler, snapshot));
      repeat_practice_loopLoopScheduler.add(practice_loopLoopScheduler);
      repeat_practice_loopLoopScheduler.add(practice_loopLoopEnd);
      repeat_practice_loopLoopScheduler.add(repeat_practiceRoutineBegin(snapshot));
      repeat_practice_loopLoopScheduler.add(repeat_practiceRoutineEachFrame());
      repeat_practice_loopLoopScheduler.add(repeat_practiceRoutineEnd(snapshot));
      repeat_practice_loopLoopScheduler.add(repeat_practice_loopLoopEndIteration(repeat_practice_loopLoopScheduler, snapshot));
    });
    
    return Scheduler.Event.NEXT;
  }
}


var practice_loop;
function practice_loopLoopBegin(practice_loopLoopScheduler, snapshot) {
  return async function() {
    TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
    
    // set up handler to look after randomisation of conditions etc
    practice_loop = new TrialHandler({
      psychoJS: psychoJS,
      nReps: 1, method: TrialHandler.Method.SEQUENTIAL,
      extraInfo: expInfo, originPath: undefined,
      trialList: practice_stream,
      seed: undefined, name: 'practice_loop'
    });
    psychoJS.experiment.addLoop(practice_loop); // add the loop to the experiment
    currentLoop = practice_loop;  // we're now the current loop
    
    // Schedule all the trials in the trialList:
    practice_loop.forEach(function() {
      snapshot = practice_loop.getSnapshot();
    
      practice_loopLoopScheduler.add(importConditions(snapshot));
      practice_loopLoopScheduler.add(go_routineRoutineBegin(snapshot));
      practice_loopLoopScheduler.add(go_routineRoutineEachFrame());
      practice_loopLoopScheduler.add(go_routineRoutineEnd(snapshot));
      const practice_trialsLoopScheduler = new Scheduler(psychoJS);
      practice_loopLoopScheduler.add(practice_trialsLoopBegin(practice_trialsLoopScheduler, snapshot));
      practice_loopLoopScheduler.add(practice_trialsLoopScheduler);
      practice_loopLoopScheduler.add(practice_trialsLoopEnd);
      practice_loopLoopScheduler.add(TrialRoutineBegin(snapshot));
      practice_loopLoopScheduler.add(TrialRoutineEachFrame());
      practice_loopLoopScheduler.add(TrialRoutineEnd(snapshot));
      practice_loopLoopScheduler.add(break_loopRoutineBegin(snapshot));
      practice_loopLoopScheduler.add(break_loopRoutineEachFrame());
      practice_loopLoopScheduler.add(break_loopRoutineEnd(snapshot));
      practice_loopLoopScheduler.add(practice_loopLoopEndIteration(practice_loopLoopScheduler, snapshot));
    });
    
    return Scheduler.Event.NEXT;
  }
}


var practice_trials;
function practice_trialsLoopBegin(practice_trialsLoopScheduler, snapshot) {
  return async function() {
    TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
    
    // set up handler to look after randomisation of conditions etc
    practice_trials = new TrialHandler({
      psychoJS: psychoJS,
      nReps: go_target, method: TrialHandler.Method.SEQUENTIAL,
      extraInfo: expInfo, originPath: undefined,
      trialList: undefined,
      seed: 12345, name: 'practice_trials'
    });
    psychoJS.experiment.addLoop(practice_trials); // add the loop to the experiment
    currentLoop = practice_trials;  // we're now the current loop
    
    // Schedule all the trials in the trialList:
    practice_trials.forEach(function() {
      snapshot = practice_trials.getSnapshot();
    
      practice_trialsLoopScheduler.add(importConditions(snapshot));
      practice_trialsLoopScheduler.add(Target_infoRoutineBegin(snapshot));
      practice_trialsLoopScheduler.add(Target_infoRoutineEachFrame());
      practice_trialsLoopScheduler.add(Target_infoRoutineEnd(snapshot));
      practice_trialsLoopScheduler.add(practice_trialsLoopEndIteration(practice_trialsLoopScheduler, snapshot));
    });
    
    return Scheduler.Event.NEXT;
  }
}


async function practice_trialsLoopEnd() {
  // terminate loop
  psychoJS.experiment.removeLoop(practice_trials);
  // update the current loop from the ExperimentHandler
  if (psychoJS.experiment._unfinishedLoops.length>0)
    currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
  else
    currentLoop = psychoJS.experiment;  // so we use addData from the experiment
  return Scheduler.Event.NEXT;
}


function practice_trialsLoopEndIteration(scheduler, snapshot) {
  // ------Prepare for next entry------
  return async function () {
    if (typeof snapshot !== 'undefined') {
      // ------Check if user ended loop early------
      if (snapshot.finished) {
        // Check for and save orphaned data
        if (psychoJS.experiment.isEntryEmpty()) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        scheduler.stop();
      } else {
        psychoJS.experiment.nextEntry(snapshot);
      }
    return Scheduler.Event.NEXT;
    }
  };
}


async function practice_loopLoopEnd() {
  // terminate loop
  psychoJS.experiment.removeLoop(practice_loop);
  // update the current loop from the ExperimentHandler
  if (psychoJS.experiment._unfinishedLoops.length>0)
    currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
  else
    currentLoop = psychoJS.experiment;  // so we use addData from the experiment
  return Scheduler.Event.NEXT;
}


function practice_loopLoopEndIteration(scheduler, snapshot) {
  // ------Prepare for next entry------
  return async function () {
    if (typeof snapshot !== 'undefined') {
      // ------Check if user ended loop early------
      if (snapshot.finished) {
        // Check for and save orphaned data
        if (psychoJS.experiment.isEntryEmpty()) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        scheduler.stop();
      } else {
        psychoJS.experiment.nextEntry(snapshot);
      }
    return Scheduler.Event.NEXT;
    }
  };
}


async function repeat_practice_loopLoopEnd() {
  // terminate loop
  psychoJS.experiment.removeLoop(repeat_practice_loop);
  // update the current loop from the ExperimentHandler
  if (psychoJS.experiment._unfinishedLoops.length>0)
    currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
  else
    currentLoop = psychoJS.experiment;  // so we use addData from the experiment
  return Scheduler.Event.NEXT;
}


function repeat_practice_loopLoopEndIteration(scheduler, snapshot) {
  // ------Prepare for next entry------
  return async function () {
    if (typeof snapshot !== 'undefined') {
      // ------Check if user ended loop early------
      if (snapshot.finished) {
        // Check for and save orphaned data
        if (psychoJS.experiment.isEntryEmpty()) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        scheduler.stop();
      } else {
        psychoJS.experiment.nextEntry(snapshot);
      }
    return Scheduler.Event.NEXT;
    }
  };
}


var SAM_instr_trials;
function SAM_instr_trialsLoopBegin(SAM_instr_trialsLoopScheduler, snapshot) {
  return async function() {
    TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
    
    // set up handler to look after randomisation of conditions etc
    SAM_instr_trials = new TrialHandler({
      psychoJS: psychoJS,
      nReps: 1, method: TrialHandler.Method.SEQUENTIAL,
      extraInfo: expInfo, originPath: undefined,
      trialList: 'SAM_loop.xlsx',
      seed: undefined, name: 'SAM_instr_trials'
    });
    psychoJS.experiment.addLoop(SAM_instr_trials); // add the loop to the experiment
    currentLoop = SAM_instr_trials;  // we're now the current loop
    
    // Schedule all the trials in the trialList:
    SAM_instr_trials.forEach(function() {
      snapshot = SAM_instr_trials.getSnapshot();
    
      SAM_instr_trialsLoopScheduler.add(importConditions(snapshot));
      SAM_instr_trialsLoopScheduler.add(SAM_instr_loopRoutineBegin(snapshot));
      SAM_instr_trialsLoopScheduler.add(SAM_instr_loopRoutineEachFrame());
      SAM_instr_trialsLoopScheduler.add(SAM_instr_loopRoutineEnd(snapshot));
      SAM_instr_trialsLoopScheduler.add(SAM_instr_trialsLoopEndIteration(SAM_instr_trialsLoopScheduler, snapshot));
    });
    
    return Scheduler.Event.NEXT;
  }
}


async function SAM_instr_trialsLoopEnd() {
  // terminate loop
  psychoJS.experiment.removeLoop(SAM_instr_trials);
  // update the current loop from the ExperimentHandler
  if (psychoJS.experiment._unfinishedLoops.length>0)
    currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
  else
    currentLoop = psychoJS.experiment;  // so we use addData from the experiment
  return Scheduler.Event.NEXT;
}


function SAM_instr_trialsLoopEndIteration(scheduler, snapshot) {
  // ------Prepare for next entry------
  return async function () {
    if (typeof snapshot !== 'undefined') {
      // ------Check if user ended loop early------
      if (snapshot.finished) {
        // Check for and save orphaned data
        if (psychoJS.experiment.isEntryEmpty()) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        scheduler.stop();
      } else {
        psychoJS.experiment.nextEntry(snapshot);
      }
    return Scheduler.Event.NEXT;
    }
  };
}


var block_loop;
function block_loopLoopBegin(block_loopLoopScheduler, snapshot) {
  return async function() {
    TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
    
    // set up handler to look after randomisation of conditions etc
    block_loop = new TrialHandler({
      psychoJS: psychoJS,
      nReps: 1, method: TrialHandler.Method.SEQUENTIAL,
      extraInfo: expInfo, originPath: undefined,
      trialList: stimuli_list,
      seed: undefined, name: 'block_loop'
    });
    psychoJS.experiment.addLoop(block_loop); // add the loop to the experiment
    currentLoop = block_loop;  // we're now the current loop
    
    // Schedule all the trials in the trialList:
    block_loop.forEach(function() {
      snapshot = block_loop.getSnapshot();
    
      block_loopLoopScheduler.add(importConditions(snapshot));
      const syllable_loopLoopScheduler = new Scheduler(psychoJS);
      block_loopLoopScheduler.add(syllable_loopLoopBegin(syllable_loopLoopScheduler, snapshot));
      block_loopLoopScheduler.add(syllable_loopLoopScheduler);
      block_loopLoopScheduler.add(syllable_loopLoopEnd);
      block_loopLoopScheduler.add(SAMRoutineBegin(snapshot));
      block_loopLoopScheduler.add(SAMRoutineEachFrame());
      block_loopLoopScheduler.add(SAMRoutineEnd(snapshot));
      block_loopLoopScheduler.add(Cont_or_breakRoutineBegin(snapshot));
      block_loopLoopScheduler.add(Cont_or_breakRoutineEachFrame());
      block_loopLoopScheduler.add(Cont_or_breakRoutineEnd(snapshot));
      block_loopLoopScheduler.add(block_loopLoopEndIteration(block_loopLoopScheduler, snapshot));
    });
    
    return Scheduler.Event.NEXT;
  }
}


var syllable_loop;
function syllable_loopLoopBegin(syllable_loopLoopScheduler, snapshot) {
  return async function() {
    TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
    
    // set up handler to look after randomisation of conditions etc
    syllable_loop = new TrialHandler({
      psychoJS: psychoJS,
      nReps: 1, method: TrialHandler.Method.SEQUENTIAL,
      extraInfo: expInfo, originPath: undefined,
      trialList: listers,
      seed: undefined, name: 'syllable_loop'
    });
    psychoJS.experiment.addLoop(syllable_loop); // add the loop to the experiment
    currentLoop = syllable_loop;  // we're now the current loop
    
    // Schedule all the trials in the trialList:
    syllable_loop.forEach(function() {
      snapshot = syllable_loop.getSnapshot();
    
      syllable_loopLoopScheduler.add(importConditions(snapshot));
      syllable_loopLoopScheduler.add(go_routineRoutineBegin(snapshot));
      syllable_loopLoopScheduler.add(go_routineRoutineEachFrame());
      syllable_loopLoopScheduler.add(go_routineRoutineEnd(snapshot));
      const trialsLoopScheduler = new Scheduler(psychoJS);
      syllable_loopLoopScheduler.add(trialsLoopBegin(trialsLoopScheduler, snapshot));
      syllable_loopLoopScheduler.add(trialsLoopScheduler);
      syllable_loopLoopScheduler.add(trialsLoopEnd);
      syllable_loopLoopScheduler.add(TrialRoutineBegin(snapshot));
      syllable_loopLoopScheduler.add(TrialRoutineEachFrame());
      syllable_loopLoopScheduler.add(TrialRoutineEnd(snapshot));
      syllable_loopLoopScheduler.add(syllable_loopLoopEndIteration(syllable_loopLoopScheduler, snapshot));
    });
    
    return Scheduler.Event.NEXT;
  }
}


var trials;
function trialsLoopBegin(trialsLoopScheduler, snapshot) {
  return async function() {
    TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
    
    // set up handler to look after randomisation of conditions etc
    trials = new TrialHandler({
      psychoJS: psychoJS,
      nReps: go_target, method: TrialHandler.Method.SEQUENTIAL,
      extraInfo: expInfo, originPath: undefined,
      trialList: undefined,
      seed: 12345, name: 'trials'
    });
    psychoJS.experiment.addLoop(trials); // add the loop to the experiment
    currentLoop = trials;  // we're now the current loop
    
    // Schedule all the trials in the trialList:
    trials.forEach(function() {
      snapshot = trials.getSnapshot();
    
      trialsLoopScheduler.add(importConditions(snapshot));
      trialsLoopScheduler.add(Target_infoRoutineBegin(snapshot));
      trialsLoopScheduler.add(Target_infoRoutineEachFrame());
      trialsLoopScheduler.add(Target_infoRoutineEnd(snapshot));
      trialsLoopScheduler.add(trialsLoopEndIteration(trialsLoopScheduler, snapshot));
    });
    
    return Scheduler.Event.NEXT;
  }
}


async function trialsLoopEnd() {
  // terminate loop
  psychoJS.experiment.removeLoop(trials);
  // update the current loop from the ExperimentHandler
  if (psychoJS.experiment._unfinishedLoops.length>0)
    currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
  else
    currentLoop = psychoJS.experiment;  // so we use addData from the experiment
  return Scheduler.Event.NEXT;
}


function trialsLoopEndIteration(scheduler, snapshot) {
  // ------Prepare for next entry------
  return async function () {
    if (typeof snapshot !== 'undefined') {
      // ------Check if user ended loop early------
      if (snapshot.finished) {
        // Check for and save orphaned data
        if (psychoJS.experiment.isEntryEmpty()) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        scheduler.stop();
      } else {
        psychoJS.experiment.nextEntry(snapshot);
      }
    return Scheduler.Event.NEXT;
    }
  };
}


async function syllable_loopLoopEnd() {
  // terminate loop
  psychoJS.experiment.removeLoop(syllable_loop);
  // update the current loop from the ExperimentHandler
  if (psychoJS.experiment._unfinishedLoops.length>0)
    currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
  else
    currentLoop = psychoJS.experiment;  // so we use addData from the experiment
  return Scheduler.Event.NEXT;
}


function syllable_loopLoopEndIteration(scheduler, snapshot) {
  // ------Prepare for next entry------
  return async function () {
    if (typeof snapshot !== 'undefined') {
      // ------Check if user ended loop early------
      if (snapshot.finished) {
        // Check for and save orphaned data
        if (psychoJS.experiment.isEntryEmpty()) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        scheduler.stop();
      } else {
        psychoJS.experiment.nextEntry(snapshot);
      }
    return Scheduler.Event.NEXT;
    }
  };
}


async function block_loopLoopEnd() {
  // terminate loop
  psychoJS.experiment.removeLoop(block_loop);
  // update the current loop from the ExperimentHandler
  if (psychoJS.experiment._unfinishedLoops.length>0)
    currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
  else
    currentLoop = psychoJS.experiment;  // so we use addData from the experiment
  return Scheduler.Event.NEXT;
}


function block_loopLoopEndIteration(scheduler, snapshot) {
  // ------Prepare for next entry------
  return async function () {
    if (typeof snapshot !== 'undefined') {
      // ------Check if user ended loop early------
      if (snapshot.finished) {
        // Check for and save orphaned data
        if (psychoJS.experiment.isEntryEmpty()) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        scheduler.stop();
      } else {
        psychoJS.experiment.nextEntry(snapshot);
      }
    return Scheduler.Event.NEXT;
    }
  };
}


var Instr_4MaxDurationReached;
var Instr_4MaxDuration;
var Instr_4Components;
function Instr_4RoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'Instr_4' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    Instr_4Clock.reset();
    routineTimer.reset();
    Instr_4MaxDurationReached = false;
    // update component parameters for each repeat
    sound_pract_trunc.isFinished = false;
    sound_pract_trunc.setValue(syllable_path);
    sound_pract_trunc.setVolume(1.0);
    psychoJS.experiment.addData('Instr_4.started', globalClock.getTime());
    Instr_4MaxDuration = 0.35
    // keep track of which components have finished
    Instr_4Components = [];
    Instr_4Components.push(sound_pract_trunc);
    Instr_4Components.push(text_4);
    
    Instr_4Components.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function Instr_4RoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'Instr_4' ---
    // get current time
    t = Instr_4Clock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    // is it time to end the Routine? (based on local clock)
    if (t > Instr_4MaxDuration) {
        Instr_4MaxDurationReached = true
        continueRoutine = false
    }
    if (sound_pract_trunc.status === STARTED) {
        sound_pract_trunc.isPlaying = true;
        if (t >= (sound_pract_trunc.getDuration() + sound_pract_trunc.tStart)) {
            sound_pract_trunc.isFinished = true;
        }
    }
    // start/stop sound_pract_trunc
    if (t >= 0.05 && sound_pract_trunc.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      sound_pract_trunc.tStart = t;  // (not accounting for frame time here)
      sound_pract_trunc.frameNStart = frameN;  // exact frame index
      
      psychoJS.window.callOnFlip(function(){ sound_pract_trunc.play(); });  // screen flip
      sound_pract_trunc.status = PsychoJS.Status.STARTED;
    }
    if (sound_pract_trunc.status === PsychoJS.Status.STARTED && Boolean(false) || sound_pract_trunc.isFinished) {
      // keep track of stop time/frame for later
      sound_pract_trunc.tStop = t;  // not accounting for scr refresh
      sound_pract_trunc.frameNStop = frameN;  // exact frame index
      // update status
      sound_pract_trunc.status = PsychoJS.Status.FINISHED;
      // stop playback
      sound_pract_trunc.stop();
    }
    
    // *text_4* updates
    if (t >= 0.0 && text_4.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      text_4.tStart = t;  // (not accounting for frame time here)
      text_4.frameNStart = frameN;  // exact frame index
      
      text_4.setAutoDraw(true);
    }
    
    
    // if text_4 is active this frame...
    if (text_4.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 2 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (text_4.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      text_4.tStop = t;  // not accounting for scr refresh
      text_4.frameNStop = frameN;  // exact frame index
      // update status
      text_4.status = PsychoJS.Status.FINISHED;
      text_4.setAutoDraw(false);
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    Instr_4Components.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function Instr_4RoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'Instr_4' ---
    Instr_4Components.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    psychoJS.experiment.addData('Instr_4.stopped', globalClock.getTime());
    sound_pract_trunc.stop();  // ensure sound has stopped at end of Routine
    // the Routine "Instr_4" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var Instr_5MaxDurationReached;
var Instr_5MaxDuration;
var Instr_5Components;
function Instr_5RoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'Instr_5' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    Instr_5Clock.reset();
    routineTimer.reset();
    Instr_5MaxDurationReached = false;
    // update component parameters for each repeat
    // setup some python lists for storing info about the click_Instr_5
    // current position of the mouse:
    click_Instr_5.x = [];
    click_Instr_5.y = [];
    click_Instr_5.leftButton = [];
    click_Instr_5.midButton = [];
    click_Instr_5.rightButton = [];
    click_Instr_5.time = [];
    click_Instr_5.clicked_name = [];
    gotValidClick = false; // until a click is received
    psychoJS.experiment.addData('Instr_5.started', globalClock.getTime());
    Instr_5MaxDuration = null
    // keep track of which components have finished
    Instr_5Components = [];
    Instr_5Components.push(Instr_5_text);
    Instr_5Components.push(Instr_5_text_2);
    Instr_5Components.push(click_Instr_5);
    
    Instr_5Components.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function Instr_5RoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'Instr_5' ---
    // get current time
    t = Instr_5Clock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *Instr_5_text* updates
    if (t >= 0.0 && Instr_5_text.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      Instr_5_text.tStart = t;  // (not accounting for frame time here)
      Instr_5_text.frameNStart = frameN;  // exact frame index
      
      Instr_5_text.setAutoDraw(true);
    }
    
    
    // if Instr_5_text is active this frame...
    if (Instr_5_text.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *Instr_5_text_2* updates
    if (t >= 0 && Instr_5_text_2.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      Instr_5_text_2.tStart = t;  // (not accounting for frame time here)
      Instr_5_text_2.frameNStart = frameN;  // exact frame index
      
      Instr_5_text_2.setAutoDraw(true);
    }
    
    
    // if Instr_5_text_2 is active this frame...
    if (Instr_5_text_2.status === PsychoJS.Status.STARTED) {
    }
    
    // *click_Instr_5* updates
    if (t >= 0 && click_Instr_5.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      click_Instr_5.tStart = t;  // (not accounting for frame time here)
      click_Instr_5.frameNStart = frameN;  // exact frame index
      
      click_Instr_5.status = PsychoJS.Status.STARTED;
      click_Instr_5.mouseClock.reset();
      prevButtonState = click_Instr_5.getPressed();  // if button is down already this ISN'T a new click
    }
    
    // if click_Instr_5 is active this frame...
    if (click_Instr_5.status === PsychoJS.Status.STARTED) {
      _mouseButtons = click_Instr_5.getPressed();
      if (!_mouseButtons.every( (e,i,) => (e == prevButtonState[i]) )) { // button state changed?
        prevButtonState = _mouseButtons;
        if (_mouseButtons.reduce( (e, acc) => (e+acc) ) > 0) { // state changed to a new click
          // check if the mouse was inside our 'clickable' objects
          gotValidClick = false;
          click_Instr_5.clickableObjects = eval(Instr_2_text_2)
          ;// make sure the mouse's clickable objects are an array
          if (!Array.isArray(click_Instr_5.clickableObjects)) {
              click_Instr_5.clickableObjects = [click_Instr_5.clickableObjects];
          }
          // iterate through clickable objects and check each
          for (const obj of click_Instr_5.clickableObjects) {
              if (obj.contains(click_Instr_5)) {
                  gotValidClick = true;
                  click_Instr_5.clicked_name.push(obj.name);
              }
          }
          if (!gotValidClick) {
              click_Instr_5.clicked_name.push(null);
          }
          _mouseXYs = click_Instr_5.getPos();
          click_Instr_5.x.push(_mouseXYs[0]);
          click_Instr_5.y.push(_mouseXYs[1]);
          click_Instr_5.leftButton.push(_mouseButtons[0]);
          click_Instr_5.midButton.push(_mouseButtons[1]);
          click_Instr_5.rightButton.push(_mouseButtons[2]);
          click_Instr_5.time.push(click_Instr_5.mouseClock.getTime());
          if (gotValidClick === true) { // end routine on response
            continueRoutine = false;
          }
        }
      }
    }
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    Instr_5Components.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function Instr_5RoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'Instr_5' ---
    Instr_5Components.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    psychoJS.experiment.addData('Instr_5.stopped', globalClock.getTime());
    // store data for psychoJS.experiment (ExperimentHandler)
    psychoJS.experiment.addData('click_Instr_5.x', click_Instr_5.x);
    psychoJS.experiment.addData('click_Instr_5.y', click_Instr_5.y);
    psychoJS.experiment.addData('click_Instr_5.leftButton', click_Instr_5.leftButton);
    psychoJS.experiment.addData('click_Instr_5.midButton', click_Instr_5.midButton);
    psychoJS.experiment.addData('click_Instr_5.rightButton', click_Instr_5.rightButton);
    psychoJS.experiment.addData('click_Instr_5.time', click_Instr_5.time);
    psychoJS.experiment.addData('click_Instr_5.clicked_name', click_Instr_5.clicked_name);
    
    // the Routine "Instr_5" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var go_routineMaxDurationReached;
var go_routineMaxDuration;
var go_routineComponents;
function go_routineRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'go_routine' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    go_routineClock.reset();
    routineTimer.reset();
    go_routineMaxDurationReached = false;
    // update component parameters for each repeat
    psychoJS.experiment.addData('go_routine.started', globalClock.getTime());
    go_routineMaxDuration = null
    // keep track of which components have finished
    go_routineComponents = [];
    
    go_routineComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function go_routineRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'go_routine' ---
    // get current time
    t = go_routineClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    // Run 'Each Frame' code from code_5
    if ((trialNumber === 0)) {
        go_target = 1;
    } else {
        go_target = 0;
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    go_routineComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function go_routineRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'go_routine' ---
    go_routineComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    psychoJS.experiment.addData('go_routine.stopped', globalClock.getTime());
    // the Routine "go_routine" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var Target_infoMaxDurationReached;
var c_target_path;
var Target_infoMaxDuration;
var Target_infoComponents;
function Target_infoRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'Target_info' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    Target_infoClock.reset(routineTimer.getTime());
    routineTimer.add(6.000000);
    Target_infoMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from code_3
    psychoJS.eventManager.clearEvents();
    c_target_path = ((target_syll_path + target) + ".mp3");
    
    text_2.setText('The target of this trial is\n\n\n');
    target_wind.setText(target);
    sound_target_info.isFinished = false;
    sound_target_info.setValue(c_target_path);
    sound_target_info.secs=5;
    sound_target_info.setVolume(1.0);
    psychoJS.experiment.addData('Target_info.started', globalClock.getTime());
    Target_infoMaxDuration = null
    // keep track of which components have finished
    Target_infoComponents = [];
    Target_infoComponents.push(text_2);
    Target_infoComponents.push(target_wind);
    Target_infoComponents.push(sound_target_info);
    
    Target_infoComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function Target_infoRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'Target_info' ---
    // get current time
    t = Target_infoClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *text_2* updates
    if (t >= 0.0 && text_2.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      text_2.tStart = t;  // (not accounting for frame time here)
      text_2.frameNStart = frameN;  // exact frame index
      
      text_2.setAutoDraw(true);
    }
    
    
    // if text_2 is active this frame...
    if (text_2.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 6 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (text_2.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      text_2.tStop = t;  // not accounting for scr refresh
      text_2.frameNStop = frameN;  // exact frame index
      // update status
      text_2.status = PsychoJS.Status.FINISHED;
      text_2.setAutoDraw(false);
    }
    
    
    // *target_wind* updates
    if (t >= 0.0 && target_wind.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      target_wind.tStart = t;  // (not accounting for frame time here)
      target_wind.frameNStart = frameN;  // exact frame index
      
      target_wind.setAutoDraw(true);
    }
    
    
    // if target_wind is active this frame...
    if (target_wind.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 6 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (target_wind.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      target_wind.tStop = t;  // not accounting for scr refresh
      target_wind.frameNStop = frameN;  // exact frame index
      // update status
      target_wind.status = PsychoJS.Status.FINISHED;
      target_wind.setAutoDraw(false);
    }
    
    if (sound_target_info.status === STARTED) {
        sound_target_info.isPlaying = true;
        if (t >= (sound_target_info.getDuration() + sound_target_info.tStart)) {
            sound_target_info.isFinished = true;
        }
    }
    // start/stop sound_target_info
    if (t >= 1 && sound_target_info.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      sound_target_info.tStart = t;  // (not accounting for frame time here)
      sound_target_info.frameNStart = frameN;  // exact frame index
      
      psychoJS.window.callOnFlip(function(){ sound_target_info.play(); });  // screen flip
      sound_target_info.status = PsychoJS.Status.STARTED;
    }
    frameRemains = 1 + 5 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (sound_target_info.status === PsychoJS.Status.STARTED && t >= frameRemains || sound_target_info.isFinished) {
      // keep track of stop time/frame for later
      sound_target_info.tStop = t;  // not accounting for scr refresh
      sound_target_info.frameNStop = frameN;  // exact frame index
      // update status
      sound_target_info.status = PsychoJS.Status.FINISHED;
      // stop playback
      sound_target_info.stop();
    }
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    Target_infoComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine && routineTimer.getTime() > 0) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function Target_infoRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'Target_info' ---
    Target_infoComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    psychoJS.experiment.addData('Target_info.stopped', globalClock.getTime());
    // Run 'End Routine' code from code_3
    trialNumber = (trialNumber + 1);
    
    sound_target_info.stop();  // ensure sound has stopped at end of Routine
    if (routineForceEnded) {
        routineTimer.reset();} else if (Target_infoMaxDurationReached) {
        Target_infoClock.add(Target_infoMaxDuration);
    } else {
        Target_infoClock.add(6.000000);
    }
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var Instr_6MaxDurationReached;
var Instr_6MaxDuration;
var Instr_6Components;
function Instr_6RoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'Instr_6' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    Instr_6Clock.reset();
    routineTimer.reset();
    Instr_6MaxDurationReached = false;
    // update component parameters for each repeat
    sound_pract_trunc_2.isFinished = false;
    sound_pract_trunc_2.setValue(syllable_path);
    sound_pract_trunc_2.setVolume(1.0);
    text_7.setText(target);
    psychoJS.experiment.addData('Instr_6.started', globalClock.getTime());
    Instr_6MaxDuration = 0.35
    // keep track of which components have finished
    Instr_6Components = [];
    Instr_6Components.push(sound_pract_trunc_2);
    Instr_6Components.push(text_7);
    
    Instr_6Components.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function Instr_6RoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'Instr_6' ---
    // get current time
    t = Instr_6Clock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    // is it time to end the Routine? (based on local clock)
    if (t > Instr_6MaxDuration) {
        Instr_6MaxDurationReached = true
        continueRoutine = false
    }
    if (sound_pract_trunc_2.status === STARTED) {
        sound_pract_trunc_2.isPlaying = true;
        if (t >= (sound_pract_trunc_2.getDuration() + sound_pract_trunc_2.tStart)) {
            sound_pract_trunc_2.isFinished = true;
        }
    }
    // start/stop sound_pract_trunc_2
    if (t >= 0.05 && sound_pract_trunc_2.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      sound_pract_trunc_2.tStart = t;  // (not accounting for frame time here)
      sound_pract_trunc_2.frameNStart = frameN;  // exact frame index
      
      psychoJS.window.callOnFlip(function(){ sound_pract_trunc_2.play(); });  // screen flip
      sound_pract_trunc_2.status = PsychoJS.Status.STARTED;
    }
    if (sound_pract_trunc_2.status === PsychoJS.Status.STARTED && Boolean(false) || sound_pract_trunc_2.isFinished) {
      // keep track of stop time/frame for later
      sound_pract_trunc_2.tStop = t;  // not accounting for scr refresh
      sound_pract_trunc_2.frameNStop = frameN;  // exact frame index
      // update status
      sound_pract_trunc_2.status = PsychoJS.Status.FINISHED;
      // stop playback
      sound_pract_trunc_2.stop();
    }
    
    // *text_7* updates
    if (t >= 0.0 && text_7.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      text_7.tStart = t;  // (not accounting for frame time here)
      text_7.frameNStart = frameN;  // exact frame index
      
      text_7.setAutoDraw(true);
    }
    
    
    // if text_7 is active this frame...
    if (text_7.status === PsychoJS.Status.STARTED) {
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    Instr_6Components.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function Instr_6RoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'Instr_6' ---
    Instr_6Components.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    psychoJS.experiment.addData('Instr_6.stopped', globalClock.getTime());
    sound_pract_trunc_2.stop();  // ensure sound has stopped at end of Routine
    // Run 'End Routine' code from code_7
    trialNumber = (trialNumber + 1);
    
    // the Routine "Instr_6" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var Instr_7MaxDurationReached;
var Instr_7MaxDuration;
var Instr_7Components;
function Instr_7RoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'Instr_7' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    Instr_7Clock.reset();
    routineTimer.reset();
    Instr_7MaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from code_8
    trialNumber = 0;
    
    psychoJS.experiment.addData('Instr_7.started', globalClock.getTime());
    Instr_7MaxDuration = null
    // keep track of which components have finished
    Instr_7Components = [];
    
    Instr_7Components.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function Instr_7RoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'Instr_7' ---
    // get current time
    t = Instr_7Clock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    Instr_7Components.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function Instr_7RoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'Instr_7' ---
    Instr_7Components.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    psychoJS.experiment.addData('Instr_7.stopped', globalClock.getTime());
    // the Routine "Instr_7" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var feedb_InstrMaxDurationReached;
var feedb_InstrMaxDuration;
var feedb_InstrComponents;
function feedb_InstrRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'feedb_Instr' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    feedb_InstrClock.reset();
    routineTimer.reset();
    feedb_InstrMaxDurationReached = false;
    // update component parameters for each repeat
    pos_image.setImage(pos_feedback);
    neg_image.setImage(neg_feedback);
    // setup some python lists for storing info about the instr_feedb_click
    // current position of the mouse:
    instr_feedb_click.x = [];
    instr_feedb_click.y = [];
    instr_feedb_click.leftButton = [];
    instr_feedb_click.midButton = [];
    instr_feedb_click.rightButton = [];
    instr_feedb_click.time = [];
    instr_feedb_click.clicked_name = [];
    gotValidClick = false; // until a click is received
    psychoJS.experiment.addData('feedb_Instr.started', globalClock.getTime());
    feedb_InstrMaxDuration = null
    // keep track of which components have finished
    feedb_InstrComponents = [];
    feedb_InstrComponents.push(pos_image);
    feedb_InstrComponents.push(neg_image);
    feedb_InstrComponents.push(Feedb_instr);
    feedb_InstrComponents.push(Instr_feedb);
    feedb_InstrComponents.push(instr_feedb_click);
    
    feedb_InstrComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function feedb_InstrRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'feedb_Instr' ---
    // get current time
    t = feedb_InstrClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *pos_image* updates
    if (t >= 0.0 && pos_image.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      pos_image.tStart = t;  // (not accounting for frame time here)
      pos_image.frameNStart = frameN;  // exact frame index
      
      pos_image.setAutoDraw(true);
    }
    
    
    // if pos_image is active this frame...
    if (pos_image.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *neg_image* updates
    if (t >= 0.0 && neg_image.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      neg_image.tStart = t;  // (not accounting for frame time here)
      neg_image.frameNStart = frameN;  // exact frame index
      
      neg_image.setAutoDraw(true);
    }
    
    
    // if neg_image is active this frame...
    if (neg_image.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *Feedb_instr* updates
    if (t >= 0.0 && Feedb_instr.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      Feedb_instr.tStart = t;  // (not accounting for frame time here)
      Feedb_instr.frameNStart = frameN;  // exact frame index
      
      Feedb_instr.setAutoDraw(true);
    }
    
    
    // if Feedb_instr is active this frame...
    if (Feedb_instr.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *Instr_feedb* updates
    if (t >= 0.0 && Instr_feedb.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      Instr_feedb.tStart = t;  // (not accounting for frame time here)
      Instr_feedb.frameNStart = frameN;  // exact frame index
      
      Instr_feedb.setAutoDraw(true);
    }
    
    
    // if Instr_feedb is active this frame...
    if (Instr_feedb.status === PsychoJS.Status.STARTED) {
    }
    
    // *instr_feedb_click* updates
    if (t >= 0.0 && instr_feedb_click.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      instr_feedb_click.tStart = t;  // (not accounting for frame time here)
      instr_feedb_click.frameNStart = frameN;  // exact frame index
      
      instr_feedb_click.status = PsychoJS.Status.STARTED;
      instr_feedb_click.mouseClock.reset();
      prevButtonState = instr_feedb_click.getPressed();  // if button is down already this ISN'T a new click
    }
    
    // if instr_feedb_click is active this frame...
    if (instr_feedb_click.status === PsychoJS.Status.STARTED) {
      _mouseButtons = instr_feedb_click.getPressed();
      if (!_mouseButtons.every( (e,i,) => (e == prevButtonState[i]) )) { // button state changed?
        prevButtonState = _mouseButtons;
        if (_mouseButtons.reduce( (e, acc) => (e+acc) ) > 0) { // state changed to a new click
          // check if the mouse was inside our 'clickable' objects
          gotValidClick = false;
          instr_feedb_click.clickableObjects = eval(Instr_feedb)
          ;// make sure the mouse's clickable objects are an array
          if (!Array.isArray(instr_feedb_click.clickableObjects)) {
              instr_feedb_click.clickableObjects = [instr_feedb_click.clickableObjects];
          }
          // iterate through clickable objects and check each
          for (const obj of instr_feedb_click.clickableObjects) {
              if (obj.contains(instr_feedb_click)) {
                  gotValidClick = true;
                  instr_feedb_click.clicked_name.push(obj.name);
              }
          }
          if (!gotValidClick) {
              instr_feedb_click.clicked_name.push(null);
          }
          _mouseXYs = instr_feedb_click.getPos();
          instr_feedb_click.x.push(_mouseXYs[0]);
          instr_feedb_click.y.push(_mouseXYs[1]);
          instr_feedb_click.leftButton.push(_mouseButtons[0]);
          instr_feedb_click.midButton.push(_mouseButtons[1]);
          instr_feedb_click.rightButton.push(_mouseButtons[2]);
          instr_feedb_click.time.push(instr_feedb_click.mouseClock.getTime());
          if (gotValidClick === true) { // end routine on response
            continueRoutine = false;
          }
        }
      }
    }
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    feedb_InstrComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function feedb_InstrRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'feedb_Instr' ---
    feedb_InstrComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    psychoJS.experiment.addData('feedb_Instr.stopped', globalClock.getTime());
    // store data for psychoJS.experiment (ExperimentHandler)
    psychoJS.experiment.addData('instr_feedb_click.x', instr_feedb_click.x);
    psychoJS.experiment.addData('instr_feedb_click.y', instr_feedb_click.y);
    psychoJS.experiment.addData('instr_feedb_click.leftButton', instr_feedb_click.leftButton);
    psychoJS.experiment.addData('instr_feedb_click.midButton', instr_feedb_click.midButton);
    psychoJS.experiment.addData('instr_feedb_click.rightButton', instr_feedb_click.rightButton);
    psychoJS.experiment.addData('instr_feedb_click.time', instr_feedb_click.time);
    psychoJS.experiment.addData('instr_feedb_click.clicked_name', instr_feedb_click.clicked_name);
    
    // the Routine "feedb_Instr" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var Instr_8MaxDurationReached;
var Instr_8MaxDuration;
var Instr_8Components;
function Instr_8RoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'Instr_8' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    Instr_8Clock.reset();
    routineTimer.reset();
    Instr_8MaxDurationReached = false;
    // update component parameters for each repeat
    // setup some python lists for storing info about the click_instr_8
    // current position of the mouse:
    click_instr_8.x = [];
    click_instr_8.y = [];
    click_instr_8.leftButton = [];
    click_instr_8.midButton = [];
    click_instr_8.rightButton = [];
    click_instr_8.time = [];
    click_instr_8.clicked_name = [];
    gotValidClick = false; // until a click is received
    psychoJS.experiment.addData('Instr_8.started', globalClock.getTime());
    Instr_8MaxDuration = null
    // keep track of which components have finished
    Instr_8Components = [];
    Instr_8Components.push(text_8Instr_8_text_1);
    Instr_8Components.push(Instr_8_text_2);
    Instr_8Components.push(click_instr_8);
    
    Instr_8Components.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function Instr_8RoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'Instr_8' ---
    // get current time
    t = Instr_8Clock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *text_8Instr_8_text_1* updates
    if (t >= 0.0 && text_8Instr_8_text_1.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      text_8Instr_8_text_1.tStart = t;  // (not accounting for frame time here)
      text_8Instr_8_text_1.frameNStart = frameN;  // exact frame index
      
      text_8Instr_8_text_1.setAutoDraw(true);
    }
    
    
    // if text_8Instr_8_text_1 is active this frame...
    if (text_8Instr_8_text_1.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *Instr_8_text_2* updates
    if (t >= 2 && Instr_8_text_2.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      Instr_8_text_2.tStart = t;  // (not accounting for frame time here)
      Instr_8_text_2.frameNStart = frameN;  // exact frame index
      
      Instr_8_text_2.setAutoDraw(true);
    }
    
    
    // if Instr_8_text_2 is active this frame...
    if (Instr_8_text_2.status === PsychoJS.Status.STARTED) {
    }
    
    // *click_instr_8* updates
    if (t >= 0 && click_instr_8.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      click_instr_8.tStart = t;  // (not accounting for frame time here)
      click_instr_8.frameNStart = frameN;  // exact frame index
      
      click_instr_8.status = PsychoJS.Status.STARTED;
      click_instr_8.mouseClock.reset();
      prevButtonState = click_instr_8.getPressed();  // if button is down already this ISN'T a new click
    }
    
    // if click_instr_8 is active this frame...
    if (click_instr_8.status === PsychoJS.Status.STARTED) {
      _mouseButtons = click_instr_8.getPressed();
      if (!_mouseButtons.every( (e,i,) => (e == prevButtonState[i]) )) { // button state changed?
        prevButtonState = _mouseButtons;
        if (_mouseButtons.reduce( (e, acc) => (e+acc) ) > 0) { // state changed to a new click
          // check if the mouse was inside our 'clickable' objects
          gotValidClick = false;
          click_instr_8.clickableObjects = eval(Instr_8_text_2)
          ;// make sure the mouse's clickable objects are an array
          if (!Array.isArray(click_instr_8.clickableObjects)) {
              click_instr_8.clickableObjects = [click_instr_8.clickableObjects];
          }
          // iterate through clickable objects and check each
          for (const obj of click_instr_8.clickableObjects) {
              if (obj.contains(click_instr_8)) {
                  gotValidClick = true;
                  click_instr_8.clicked_name.push(obj.name);
              }
          }
          if (!gotValidClick) {
              click_instr_8.clicked_name.push(null);
          }
          _mouseXYs = click_instr_8.getPos();
          click_instr_8.x.push(_mouseXYs[0]);
          click_instr_8.y.push(_mouseXYs[1]);
          click_instr_8.leftButton.push(_mouseButtons[0]);
          click_instr_8.midButton.push(_mouseButtons[1]);
          click_instr_8.rightButton.push(_mouseButtons[2]);
          click_instr_8.time.push(click_instr_8.mouseClock.getTime());
          if (gotValidClick === true) { // end routine on response
            continueRoutine = false;
          }
        }
      }
    }
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    Instr_8Components.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function Instr_8RoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'Instr_8' ---
    Instr_8Components.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    psychoJS.experiment.addData('Instr_8.stopped', globalClock.getTime());
    // store data for psychoJS.experiment (ExperimentHandler)
    psychoJS.experiment.addData('click_instr_8.x', click_instr_8.x);
    psychoJS.experiment.addData('click_instr_8.y', click_instr_8.y);
    psychoJS.experiment.addData('click_instr_8.leftButton', click_instr_8.leftButton);
    psychoJS.experiment.addData('click_instr_8.midButton', click_instr_8.midButton);
    psychoJS.experiment.addData('click_instr_8.rightButton', click_instr_8.rightButton);
    psychoJS.experiment.addData('click_instr_8.time', click_instr_8.time);
    psychoJS.experiment.addData('click_instr_8.clicked_name', click_instr_8.clicked_name);
    
    // the Routine "Instr_8" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var TrialMaxDurationReached;
var _key_resp_allKeys;
var TrialMaxDuration;
var TrialComponents;
function TrialRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'Trial' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    TrialClock.reset();
    routineTimer.reset();
    TrialMaxDurationReached = false;
    // update component parameters for each repeat
    Syllable.isFinished = false;
    Syllable.setValue(syllable_path);
    Syllable.secs=21;
    Syllable.setVolume(1.0);
    key_resp.keys = undefined;
    key_resp.rt = undefined;
    _key_resp_allKeys = [];
    target_syll.setText(target);
    // Run 'Begin Routine' code from code_6
    //accuracy = null;
    if ((is_target === 1)) {
        is_recording = true;
        TargetClock.reset();
        target_pos = syllable_pos;
        target_rep = repetition;
    }
    
    feedb_image.setImage('empty.png');
    psychoJS.experiment.addData('Trial.started', globalClock.getTime());
    TrialMaxDuration = 0.35
    // keep track of which components have finished
    TrialComponents = [];
    TrialComponents.push(Syllable);
    TrialComponents.push(key_resp);
    TrialComponents.push(target_syll);
    TrialComponents.push(feedb_image);
    
    TrialComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


var keys;
var RT;
function TrialRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'Trial' ---
    // get current time
    t = TrialClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    // is it time to end the Routine? (based on local clock)
    if (t > TrialMaxDuration) {
        TrialMaxDurationReached = true
        continueRoutine = false
    }
    if (Syllable.status === STARTED) {
        Syllable.isPlaying = true;
        if (t >= (Syllable.getDuration() + Syllable.tStart)) {
            Syllable.isFinished = true;
        }
    }
    // start/stop Syllable
    if (frameN >= 3 && Syllable.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      Syllable.tStart = t;  // (not accounting for frame time here)
      Syllable.frameNStart = frameN;  // exact frame index
      
      psychoJS.window.callOnFlip(function(){ Syllable.play(); });  // screen flip
      Syllable.status = PsychoJS.Status.STARTED;
    }
    if (Syllable.status === PsychoJS.Status.STARTED && frameN >= (Syllable.frameNStart + 21) || Syllable.isFinished) {
      // keep track of stop time/frame for later
      Syllable.tStop = t;  // not accounting for scr refresh
      Syllable.frameNStop = frameN;  // exact frame index
      // update status
      Syllable.status = PsychoJS.Status.FINISHED;
      // stop playback
      Syllable.stop();
    }
    
    // *key_resp* updates
    if (t >= 0 && key_resp.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      key_resp.tStart = t;  // (not accounting for frame time here)
      key_resp.frameNStart = frameN;  // exact frame index
      
      // keyboard checking is just starting
      psychoJS.window.callOnFlip(function() { key_resp.clock.reset(); });  // t=0 on next screen flip
      psychoJS.window.callOnFlip(function() { key_resp.start(); }); // start on screen flip
      psychoJS.window.callOnFlip(function() { key_resp.clearEvents(); });
    }
    
    // if key_resp is active this frame...
    if (key_resp.status === PsychoJS.Status.STARTED) {
      let theseKeys = key_resp.getKeys({keyList: 'space', waitRelease: false});
      _key_resp_allKeys = _key_resp_allKeys.concat(theseKeys);
      if (_key_resp_allKeys.length > 0) {
        key_resp.keys = _key_resp_allKeys.map((key) => key.name);  // storing all keys
        key_resp.rt = _key_resp_allKeys.map((key) => key.rt);
        key_resp.duration = _key_resp_allKeys.map((key) => key.duration);
      }
    }
    
    
    // *target_syll* updates
    if (t >= 0.0 && target_syll.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      target_syll.tStart = t;  // (not accounting for frame time here)
      target_syll.frameNStart = frameN;  // exact frame index
      
      target_syll.setAutoDraw(true);
    }
    
    
    // if target_syll is active this frame...
    if (target_syll.status === PsychoJS.Status.STARTED) {
    }
    
    // Run 'Each Frame' code from code_6
    //psychoJS.experiment.autoSave = false;
    
    if ((show_image === false)) {
        feedb_image.setAutoDraw(false, false);
    }
    
    if ((is_recording === true)) {
        //accuracy = 0;
        keys = psychoJS.eventManager.getKeys({"keyList": ["space"]});
        if (keys.length>0) {
            //console.log("space bar pressed")
            RT = TargetClock.getTime();
            psychoJS.experiment.addData("RTms", (RT * 1000));
            is_recording = false;
            ImageTimerClock.reset();
            show_image = true;
            if (((RT * 1000) > 1200)) {
                accuracy = 0;
                feedb_image.setImage(neg_feedback, false);
                //feedb_image_2.setAutoDraw(true);
                psychoJS.experiment.addData("accuracy",accuracy);
                resp_corr.push(accuracy);
            } else {
                if (((RT * 1000) <= 1200)) {
                    accuracy = 1;
                    feedb_image.setImage(pos_feedback, false);
                    //feedb_image_2.setAutoDraw(true);
                    psychoJS.experiment.addData("accuracy",accuracy);
                    resp_corr.push(accuracy);
                }
            }
        feedb_image.setAutoDraw(true, false);
        } else {
            if (((TargetClock.getTime() * 1000) > 1200)) {
                accuracy = 0;
                is_recording = false;
                feedb_image.setImage(neg_feedback, false);
                feedb_image.setAutoDraw(true, false);
                ImageTimerClock.reset();
                show_image = true;
                psychoJS.experiment.addData("accuracy",accuracy);
                    resp_corr.push(accuracy);
                }
            }
            // Clear the events so we can check for new key presses in the next frame
            psychoJS.eventManager.clearEvents();
    
             } else {
    
            keys = psychoJS.eventManager.getKeys({"keyList": ["space"]});
            //accuracy = 0;
    
        if (keys.length>0) {   
            ImageTimerClock.reset();
            show_image = true;
             feedb_image.setImage(neg_feedback, false);
             feedb_image.setAutoDraw(true, false);
             psychoJS.eventManager.clearEvents();
            }
        }
    
        //resp_corr.push(accuracy); 
    
     if ((show_image === true)) {
        time_image = ImageTimerClock.getTime();
        if ((time_image >= 500)) {
            feedb_image.setAutoDraw(false, false);
            show_image = false;
            ImageTimerClock.reset();
        }
    }
    
    
    //resp_corr.push(accuracy); 
    
    
    //console.clear();
    //psychoJS.experiment.autoSave = false;
    
    // *feedb_image* updates
    if (t >= 0.0 && feedb_image.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      feedb_image.tStart = t;  // (not accounting for frame time here)
      feedb_image.frameNStart = frameN;  // exact frame index
      
      feedb_image.setAutoDraw(true);
    }
    
    
    // if feedb_image is active this frame...
    if (feedb_image.status === PsychoJS.Status.STARTED) {
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    TrialComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function TrialRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'Trial' ---
    TrialComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    psychoJS.experiment.addData('Trial.stopped', globalClock.getTime());
    // update the trial handler
    if (currentLoop instanceof MultiStairHandler) {
      currentLoop.addResponse(key_resp.corr, level);
    }
    psychoJS.experiment.addData('key_resp.keys', key_resp.keys);
    if (typeof key_resp.keys !== 'undefined') {  // we had a response
        psychoJS.experiment.addData('key_resp.rt', key_resp.rt);
        psychoJS.experiment.addData('key_resp.duration', key_resp.duration);
        }
    
    key_resp.stop();
    // Run 'End Routine' code from code_6
    trialNumber = (trialNumber + 1);
    psychoJS.experiment.addData("target_pos", target_pos);
    psychoJS.experiment.addData("target_rep", target_rep);
    
    //console.log(resp_corr)
    // the Routine "Trial" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var break_loopMaxDurationReached;
var respcorrsSum;
var accuracy_pract;
var perCorr;
var break_loopMaxDuration;
var break_loopComponents;
function break_loopRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'break_loop' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    break_loopClock.reset();
    routineTimer.reset();
    break_loopMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from break_loop_2
    
    respcorrsSum = resp_corr.reduce(function(x,y) { return x+y; 0})
    
    accuracy_pract = (Number.parseFloat(respcorrsSum) / 4);
    
    perCorr = (accuracy_pract * 100).toString();
    
    
    msg= `You got ${perCorr} % of the target syllables.
    Please approach the experimenter. Click HERE to continue.`   
    // resp_corr = [0, 0];
    psychoJS.experiment.addData('break_loop.started', globalClock.getTime());
    break_loopMaxDuration = null
    // keep track of which components have finished
    break_loopComponents = [];
    
    break_loopComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function break_loopRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'break_loop' ---
    // get current time
    t = break_loopClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    break_loopComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function break_loopRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'break_loop' ---
    break_loopComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    psychoJS.experiment.addData('break_loop.stopped', globalClock.getTime());
    // the Routine "break_loop" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var repeat_practiceMaxDurationReached;
var _repeat_practice_resp_allKeys;
var repeat_practiceMaxDuration;
var repeat_practiceComponents;
function repeat_practiceRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'repeat_practice' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    repeat_practiceClock.reset();
    routineTimer.reset();
    repeat_practiceMaxDurationReached = false;
    // update component parameters for each repeat
    practice_message.setText(msg);
    // setup some python lists for storing info about the repeat_pract_mouse
    // current position of the mouse:
    repeat_pract_mouse.x = [];
    repeat_pract_mouse.y = [];
    repeat_pract_mouse.leftButton = [];
    repeat_pract_mouse.midButton = [];
    repeat_pract_mouse.rightButton = [];
    repeat_pract_mouse.time = [];
    repeat_pract_mouse.clicked_name = [];
    gotValidClick = false; // until a click is received
    repeat_practice_resp.keys = undefined;
    repeat_practice_resp.rt = undefined;
    _repeat_practice_resp_allKeys = [];
    practice_message_2.setText('Click HERE to go through the practice trial again');
    psychoJS.experiment.addData('repeat_practice.started', globalClock.getTime());
    repeat_practiceMaxDuration = null
    // keep track of which components have finished
    repeat_practiceComponents = [];
    repeat_practiceComponents.push(practice_message);
    repeat_practiceComponents.push(repeat_pract_mouse);
    repeat_practiceComponents.push(repeat_practice_resp);
    repeat_practiceComponents.push(practice_message_2);
    
    repeat_practiceComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function repeat_practiceRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'repeat_practice' ---
    // get current time
    t = repeat_practiceClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *practice_message* updates
    if (t >= 0.0 && practice_message.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      practice_message.tStart = t;  // (not accounting for frame time here)
      practice_message.frameNStart = frameN;  // exact frame index
      
      practice_message.setAutoDraw(true);
    }
    
    
    // if practice_message is active this frame...
    if (practice_message.status === PsychoJS.Status.STARTED) {
    }
    
    // *repeat_pract_mouse* updates
    if (t >= 0.0 && repeat_pract_mouse.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      repeat_pract_mouse.tStart = t;  // (not accounting for frame time here)
      repeat_pract_mouse.frameNStart = frameN;  // exact frame index
      
      repeat_pract_mouse.status = PsychoJS.Status.STARTED;
      repeat_pract_mouse.mouseClock.reset();
      prevButtonState = repeat_pract_mouse.getPressed();  // if button is down already this ISN'T a new click
    }
    
    // if repeat_pract_mouse is active this frame...
    if (repeat_pract_mouse.status === PsychoJS.Status.STARTED) {
      _mouseButtons = repeat_pract_mouse.getPressed();
      if (!_mouseButtons.every( (e,i,) => (e == prevButtonState[i]) )) { // button state changed?
        prevButtonState = _mouseButtons;
        if (_mouseButtons.reduce( (e, acc) => (e+acc) ) > 0) { // state changed to a new click
          // check if the mouse was inside our 'clickable' objects
          gotValidClick = false;
          repeat_pract_mouse.clickableObjects = eval([practice_message, practice_message_2])
          ;// make sure the mouse's clickable objects are an array
          if (!Array.isArray(repeat_pract_mouse.clickableObjects)) {
              repeat_pract_mouse.clickableObjects = [repeat_pract_mouse.clickableObjects];
          }
          // iterate through clickable objects and check each
          for (const obj of repeat_pract_mouse.clickableObjects) {
              if (obj.contains(repeat_pract_mouse)) {
                  gotValidClick = true;
                  repeat_pract_mouse.clicked_name.push(obj.name);
              }
          }
          if (!gotValidClick) {
              repeat_pract_mouse.clicked_name.push(null);
          }
          _mouseXYs = repeat_pract_mouse.getPos();
          repeat_pract_mouse.x.push(_mouseXYs[0]);
          repeat_pract_mouse.y.push(_mouseXYs[1]);
          repeat_pract_mouse.leftButton.push(_mouseButtons[0]);
          repeat_pract_mouse.midButton.push(_mouseButtons[1]);
          repeat_pract_mouse.rightButton.push(_mouseButtons[2]);
          repeat_pract_mouse.time.push(repeat_pract_mouse.mouseClock.getTime());
          if (gotValidClick === true) { // end routine on response
            continueRoutine = false;
          }
        }
      }
    }
    
    // *repeat_practice_resp* updates
    if (t >= 0.0 && repeat_practice_resp.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      repeat_practice_resp.tStart = t;  // (not accounting for frame time here)
      repeat_practice_resp.frameNStart = frameN;  // exact frame index
      
      // keyboard checking is just starting
      psychoJS.window.callOnFlip(function() { repeat_practice_resp.clock.reset(); });  // t=0 on next screen flip
      psychoJS.window.callOnFlip(function() { repeat_practice_resp.start(); }); // start on screen flip
      psychoJS.window.callOnFlip(function() { repeat_practice_resp.clearEvents(); });
    }
    
    // if repeat_practice_resp is active this frame...
    if (repeat_practice_resp.status === PsychoJS.Status.STARTED) {
      let theseKeys = repeat_practice_resp.getKeys({keyList: 'j', waitRelease: false});
      _repeat_practice_resp_allKeys = _repeat_practice_resp_allKeys.concat(theseKeys);
      if (_repeat_practice_resp_allKeys.length > 0) {
        repeat_practice_resp.keys = _repeat_practice_resp_allKeys[_repeat_practice_resp_allKeys.length - 1].name;  // just the last key pressed
        repeat_practice_resp.rt = _repeat_practice_resp_allKeys[_repeat_practice_resp_allKeys.length - 1].rt;
        repeat_practice_resp.duration = _repeat_practice_resp_allKeys[_repeat_practice_resp_allKeys.length - 1].duration;
        // a response ends the routine
        continueRoutine = false;
      }
    }
    
    // Run 'Each Frame' code from repeat_pract
    if (repeat_pract_mouse.isPressedIn(practice_message)) {
        console.log("don't repeat the routine");
        repeat_practice_loop.finished = true;
    }
    
    
    // *practice_message_2* updates
    if (t >= 0.0 && practice_message_2.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      practice_message_2.tStart = t;  // (not accounting for frame time here)
      practice_message_2.frameNStart = frameN;  // exact frame index
      
      practice_message_2.setAutoDraw(true);
    }
    
    
    // if practice_message_2 is active this frame...
    if (practice_message_2.status === PsychoJS.Status.STARTED) {
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    repeat_practiceComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function repeat_practiceRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'repeat_practice' ---
    repeat_practiceComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    psychoJS.experiment.addData('repeat_practice.stopped', globalClock.getTime());
    // store data for psychoJS.experiment (ExperimentHandler)
    psychoJS.experiment.addData('repeat_pract_mouse.x', repeat_pract_mouse.x);
    psychoJS.experiment.addData('repeat_pract_mouse.y', repeat_pract_mouse.y);
    psychoJS.experiment.addData('repeat_pract_mouse.leftButton', repeat_pract_mouse.leftButton);
    psychoJS.experiment.addData('repeat_pract_mouse.midButton', repeat_pract_mouse.midButton);
    psychoJS.experiment.addData('repeat_pract_mouse.rightButton', repeat_pract_mouse.rightButton);
    psychoJS.experiment.addData('repeat_pract_mouse.time', repeat_pract_mouse.time);
    psychoJS.experiment.addData('repeat_pract_mouse.clicked_name', repeat_pract_mouse.clicked_name);
    
    // update the trial handler
    if (currentLoop instanceof MultiStairHandler) {
      currentLoop.addResponse(repeat_practice_resp.corr, level);
    }
    psychoJS.experiment.addData('repeat_practice_resp.keys', repeat_practice_resp.keys);
    if (typeof repeat_practice_resp.keys !== 'undefined') {  // we had a response
        psychoJS.experiment.addData('repeat_practice_resp.rt', repeat_practice_resp.rt);
        psychoJS.experiment.addData('repeat_practice_resp.duration', repeat_practice_resp.duration);
        routineTimer.reset();
        }
    
    repeat_practice_resp.stop();
    // Run 'End Routine' code from repeat_pract
    trialNumber = 0;
    resp_corr = [0, 0];
    
    // the Routine "repeat_practice" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var SAM_instr_loopMaxDurationReached;
var SAM_instr_loopMaxDuration;
var SAM_instr_loopComponents;
function SAM_instr_loopRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'SAM_instr_loop' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    SAM_instr_loopClock.reset();
    routineTimer.reset();
    SAM_instr_loopMaxDurationReached = false;
    // update component parameters for each repeat
    SAM_slides.setImage(Slide);
    // setup some python lists for storing info about the SAM_instr_loop_mouse
    // current position of the mouse:
    SAM_instr_loop_mouse.x = [];
    SAM_instr_loop_mouse.y = [];
    SAM_instr_loop_mouse.leftButton = [];
    SAM_instr_loop_mouse.midButton = [];
    SAM_instr_loop_mouse.rightButton = [];
    SAM_instr_loop_mouse.time = [];
    gotValidClick = false; // until a click is received
    psychoJS.experiment.addData('SAM_instr_loop.started', globalClock.getTime());
    SAM_instr_loopMaxDuration = null
    // keep track of which components have finished
    SAM_instr_loopComponents = [];
    SAM_instr_loopComponents.push(SAM_slides);
    SAM_instr_loopComponents.push(SAM_instr_loop_mouse);
    
    SAM_instr_loopComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function SAM_instr_loopRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'SAM_instr_loop' ---
    // get current time
    t = SAM_instr_loopClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *SAM_slides* updates
    if (t >= 0.0 && SAM_slides.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      SAM_slides.tStart = t;  // (not accounting for frame time here)
      SAM_slides.frameNStart = frameN;  // exact frame index
      
      SAM_slides.setAutoDraw(true);
    }
    
    
    // if SAM_slides is active this frame...
    if (SAM_slides.status === PsychoJS.Status.STARTED) {
    }
    
    // *SAM_instr_loop_mouse* updates
    if (t >= 0.0 && SAM_instr_loop_mouse.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      SAM_instr_loop_mouse.tStart = t;  // (not accounting for frame time here)
      SAM_instr_loop_mouse.frameNStart = frameN;  // exact frame index
      
      SAM_instr_loop_mouse.status = PsychoJS.Status.STARTED;
      SAM_instr_loop_mouse.mouseClock.reset();
      prevButtonState = SAM_instr_loop_mouse.getPressed();  // if button is down already this ISN'T a new click
    }
    
    // if SAM_instr_loop_mouse is active this frame...
    if (SAM_instr_loop_mouse.status === PsychoJS.Status.STARTED) {
      _mouseButtons = SAM_instr_loop_mouse.getPressed();
      if (!_mouseButtons.every( (e,i,) => (e == prevButtonState[i]) )) { // button state changed?
        prevButtonState = _mouseButtons;
        if (_mouseButtons.reduce( (e, acc) => (e+acc) ) > 0) { // state changed to a new click
          _mouseXYs = SAM_instr_loop_mouse.getPos();
          SAM_instr_loop_mouse.x.push(_mouseXYs[0]);
          SAM_instr_loop_mouse.y.push(_mouseXYs[1]);
          SAM_instr_loop_mouse.leftButton.push(_mouseButtons[0]);
          SAM_instr_loop_mouse.midButton.push(_mouseButtons[1]);
          SAM_instr_loop_mouse.rightButton.push(_mouseButtons[2]);
          SAM_instr_loop_mouse.time.push(SAM_instr_loop_mouse.mouseClock.getTime());
          // end routine on response
          continueRoutine = false;
        }
      }
    }
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    SAM_instr_loopComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function SAM_instr_loopRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'SAM_instr_loop' ---
    SAM_instr_loopComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    psychoJS.experiment.addData('SAM_instr_loop.stopped', globalClock.getTime());
    // store data for psychoJS.experiment (ExperimentHandler)
    psychoJS.experiment.addData('SAM_instr_loop_mouse.x', SAM_instr_loop_mouse.x);
    psychoJS.experiment.addData('SAM_instr_loop_mouse.y', SAM_instr_loop_mouse.y);
    psychoJS.experiment.addData('SAM_instr_loop_mouse.leftButton', SAM_instr_loop_mouse.leftButton);
    psychoJS.experiment.addData('SAM_instr_loop_mouse.midButton', SAM_instr_loop_mouse.midButton);
    psychoJS.experiment.addData('SAM_instr_loop_mouse.rightButton', SAM_instr_loop_mouse.rightButton);
    psychoJS.experiment.addData('SAM_instr_loop_mouse.time', SAM_instr_loop_mouse.time);
    
    // the Routine "SAM_instr_loop" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var SAM_1MaxDurationReached;
var SAM_1MaxDuration;
var SAM_1Components;
function SAM_1RoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'SAM_1' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    SAM_1Clock.reset();
    routineTimer.reset();
    SAM_1MaxDurationReached = false;
    // update component parameters for each repeat
    slider_valence.reset()
    slider_arousal_1.reset()
    // setup some python lists for storing info about the SAM1_mouse_2
    // current position of the mouse:
    SAM1_mouse_2.x = [];
    SAM1_mouse_2.y = [];
    SAM1_mouse_2.leftButton = [];
    SAM1_mouse_2.midButton = [];
    SAM1_mouse_2.rightButton = [];
    SAM1_mouse_2.time = [];
    SAM1_mouse_2.clicked_name = [];
    gotValidClick = false; // until a click is received
    psychoJS.experiment.addData('SAM_1.started', globalClock.getTime());
    SAM_1MaxDuration = null
    // keep track of which components have finished
    SAM_1Components = [];
    SAM_1Components.push(text_1_SAM_2);
    SAM_1Components.push(ValenceImg_2);
    SAM_1Components.push(text_valence_2);
    SAM_1Components.push(slider_valence);
    SAM_1Components.push(text_arousal);
    SAM_1Components.push(slider_arousal_1);
    SAM_1Components.push(SAM1_mouse_2);
    SAM_1Components.push(text_continue_2);
    SAM_1Components.push(arousal_image);
    
    SAM_1Components.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function SAM_1RoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'SAM_1' ---
    // get current time
    t = SAM_1Clock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *text_1_SAM_2* updates
    if (t >= 0.0 && text_1_SAM_2.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      text_1_SAM_2.tStart = t;  // (not accounting for frame time here)
      text_1_SAM_2.frameNStart = frameN;  // exact frame index
      
      text_1_SAM_2.setAutoDraw(true);
    }
    
    
    // if text_1_SAM_2 is active this frame...
    if (text_1_SAM_2.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *ValenceImg_2* updates
    if (t >= 0.0 && ValenceImg_2.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      ValenceImg_2.tStart = t;  // (not accounting for frame time here)
      ValenceImg_2.frameNStart = frameN;  // exact frame index
      
      ValenceImg_2.setAutoDraw(true);
    }
    
    
    // if ValenceImg_2 is active this frame...
    if (ValenceImg_2.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *text_valence_2* updates
    if (t >= 0.0 && text_valence_2.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      text_valence_2.tStart = t;  // (not accounting for frame time here)
      text_valence_2.frameNStart = frameN;  // exact frame index
      
      text_valence_2.setAutoDraw(true);
    }
    
    
    // if text_valence_2 is active this frame...
    if (text_valence_2.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *slider_valence* updates
    if (t >= 0.0 && slider_valence.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      slider_valence.tStart = t;  // (not accounting for frame time here)
      slider_valence.frameNStart = frameN;  // exact frame index
      
      slider_valence.setAutoDraw(true);
    }
    
    
    // if slider_valence is active this frame...
    if (slider_valence.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *text_arousal* updates
    if (t >= 0.0 && text_arousal.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      text_arousal.tStart = t;  // (not accounting for frame time here)
      text_arousal.frameNStart = frameN;  // exact frame index
      
      text_arousal.setAutoDraw(true);
    }
    
    
    // if text_arousal is active this frame...
    if (text_arousal.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *slider_arousal_1* updates
    if (t >= 0.0 && slider_arousal_1.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      slider_arousal_1.tStart = t;  // (not accounting for frame time here)
      slider_arousal_1.frameNStart = frameN;  // exact frame index
      
      slider_arousal_1.setAutoDraw(true);
    }
    
    
    // if slider_arousal_1 is active this frame...
    if (slider_arousal_1.status === PsychoJS.Status.STARTED) {
    }
    
    // *SAM1_mouse_2* updates
    if (t >= 0.0 && SAM1_mouse_2.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      SAM1_mouse_2.tStart = t;  // (not accounting for frame time here)
      SAM1_mouse_2.frameNStart = frameN;  // exact frame index
      
      SAM1_mouse_2.status = PsychoJS.Status.STARTED;
      SAM1_mouse_2.mouseClock.reset();
      prevButtonState = SAM1_mouse_2.getPressed();  // if button is down already this ISN'T a new click
    }
    
    // if SAM1_mouse_2 is active this frame...
    if (SAM1_mouse_2.status === PsychoJS.Status.STARTED) {
      _mouseButtons = SAM1_mouse_2.getPressed();
      if (!_mouseButtons.every( (e,i,) => (e == prevButtonState[i]) )) { // button state changed?
        prevButtonState = _mouseButtons;
        if (_mouseButtons.reduce( (e, acc) => (e+acc) ) > 0) { // state changed to a new click
          // check if the mouse was inside our 'clickable' objects
          gotValidClick = false;
          SAM1_mouse_2.clickableObjects = eval(text_continue_2)
          ;// make sure the mouse's clickable objects are an array
          if (!Array.isArray(SAM1_mouse_2.clickableObjects)) {
              SAM1_mouse_2.clickableObjects = [SAM1_mouse_2.clickableObjects];
          }
          // iterate through clickable objects and check each
          for (const obj of SAM1_mouse_2.clickableObjects) {
              if (obj.contains(SAM1_mouse_2)) {
                  gotValidClick = true;
                  SAM1_mouse_2.clicked_name.push(obj.name);
              }
          }
          if (!gotValidClick) {
              SAM1_mouse_2.clicked_name.push(null);
          }
          _mouseXYs = SAM1_mouse_2.getPos();
          SAM1_mouse_2.x.push(_mouseXYs[0]);
          SAM1_mouse_2.y.push(_mouseXYs[1]);
          SAM1_mouse_2.leftButton.push(_mouseButtons[0]);
          SAM1_mouse_2.midButton.push(_mouseButtons[1]);
          SAM1_mouse_2.rightButton.push(_mouseButtons[2]);
          SAM1_mouse_2.time.push(SAM1_mouse_2.mouseClock.getTime());
        }
      }
    }
    
    // *text_continue_2* updates
    if (t >= 0.0 && text_continue_2.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      text_continue_2.tStart = t;  // (not accounting for frame time here)
      text_continue_2.frameNStart = frameN;  // exact frame index
      
      text_continue_2.setAutoDraw(true);
    }
    
    
    // if text_continue_2 is active this frame...
    if (text_continue_2.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *arousal_image* updates
    if (t >= 0.0 && arousal_image.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      arousal_image.tStart = t;  // (not accounting for frame time here)
      arousal_image.frameNStart = frameN;  // exact frame index
      
      arousal_image.setAutoDraw(true);
    }
    
    
    // if arousal_image is active this frame...
    if (arousal_image.status === PsychoJS.Status.STARTED) {
    }
    
    // Run 'Each Frame' code from code_9
    if ((((responded_slider_valence && responded_mouse_valence) && responded_slider_arousal) && responded_mouse_arousal)) {
        continueRoutine = false;
    }
    if ((slider_valence.getRating() && (! responded_slider_valence))) {
        responded_slider_valence = true;
    }
    if ((gotValidClick && (! responded_mouse_valence))) {
        responded_mouse_valence = true;
    }
    if ((slider_arousal_1.getRating() && (! responded_slider_arousal))) {
        responded_slider_arousal = true;
    }
    if ((gotValidClick && (! responded_mouse_arousal))) {
        responded_mouse_arousal = true;
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    SAM_1Components.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function SAM_1RoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'SAM_1' ---
    SAM_1Components.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    psychoJS.experiment.addData('SAM_1.stopped', globalClock.getTime());
    psychoJS.experiment.addData('slider_valence.response', slider_valence.getRating());
    psychoJS.experiment.addData('slider_valence.rt', slider_valence.getRT());
    psychoJS.experiment.addData('slider_arousal_1.response', slider_arousal_1.getRating());
    psychoJS.experiment.addData('slider_arousal_1.rt', slider_arousal_1.getRT());
    // store data for psychoJS.experiment (ExperimentHandler)
    psychoJS.experiment.addData('SAM1_mouse_2.x', SAM1_mouse_2.x);
    psychoJS.experiment.addData('SAM1_mouse_2.y', SAM1_mouse_2.y);
    psychoJS.experiment.addData('SAM1_mouse_2.leftButton', SAM1_mouse_2.leftButton);
    psychoJS.experiment.addData('SAM1_mouse_2.midButton', SAM1_mouse_2.midButton);
    psychoJS.experiment.addData('SAM1_mouse_2.rightButton', SAM1_mouse_2.rightButton);
    psychoJS.experiment.addData('SAM1_mouse_2.time', SAM1_mouse_2.time);
    psychoJS.experiment.addData('SAM1_mouse_2.clicked_name', SAM1_mouse_2.clicked_name);
    
    // Run 'End Routine' code from code_9
    responded_slider_valence = false;
    responded_mouse_valence = false;
    responded_slider_arousal = false;
    responded_mouse_arousal = false;
    
    // the Routine "SAM_1" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var repeat_instructionMaxDurationReached;
var repeat_instructionMaxDuration;
var repeat_instructionComponents;
function repeat_instructionRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'repeat_instruction' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    repeat_instructionClock.reset();
    routineTimer.reset();
    repeat_instructionMaxDurationReached = false;
    // update component parameters for each repeat
    // setup some python lists for storing info about the repeat_instr_mouse
    // current position of the mouse:
    repeat_instr_mouse.x = [];
    repeat_instr_mouse.y = [];
    repeat_instr_mouse.leftButton = [];
    repeat_instr_mouse.midButton = [];
    repeat_instr_mouse.rightButton = [];
    repeat_instr_mouse.time = [];
    repeat_instr_mouse.clicked_name = [];
    gotValidClick = false; // until a click is received
    psychoJS.experiment.addData('repeat_instruction.started', globalClock.getTime());
    repeat_instructionMaxDuration = null
    // keep track of which components have finished
    repeat_instructionComponents = [];
    repeat_instructionComponents.push(rep_instr_text);
    repeat_instructionComponents.push(repeat_instr_mouse);
    
    repeat_instructionComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function repeat_instructionRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'repeat_instruction' ---
    // get current time
    t = repeat_instructionClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *rep_instr_text* updates
    if (t >= 0.0 && rep_instr_text.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      rep_instr_text.tStart = t;  // (not accounting for frame time here)
      rep_instr_text.frameNStart = frameN;  // exact frame index
      
      rep_instr_text.setAutoDraw(true);
    }
    
    
    // if rep_instr_text is active this frame...
    if (rep_instr_text.status === PsychoJS.Status.STARTED) {
    }
    
    // *repeat_instr_mouse* updates
    if (t >= 0.0 && repeat_instr_mouse.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      repeat_instr_mouse.tStart = t;  // (not accounting for frame time here)
      repeat_instr_mouse.frameNStart = frameN;  // exact frame index
      
      repeat_instr_mouse.status = PsychoJS.Status.STARTED;
      repeat_instr_mouse.mouseClock.reset();
      prevButtonState = repeat_instr_mouse.getPressed();  // if button is down already this ISN'T a new click
    }
    
    // if repeat_instr_mouse is active this frame...
    if (repeat_instr_mouse.status === PsychoJS.Status.STARTED) {
      _mouseButtons = repeat_instr_mouse.getPressed();
      if (!_mouseButtons.every( (e,i,) => (e == prevButtonState[i]) )) { // button state changed?
        prevButtonState = _mouseButtons;
        if (_mouseButtons.reduce( (e, acc) => (e+acc) ) > 0) { // state changed to a new click
          // check if the mouse was inside our 'clickable' objects
          gotValidClick = false;
          repeat_instr_mouse.clickableObjects = eval(rep_instr_text)
          ;// make sure the mouse's clickable objects are an array
          if (!Array.isArray(repeat_instr_mouse.clickableObjects)) {
              repeat_instr_mouse.clickableObjects = [repeat_instr_mouse.clickableObjects];
          }
          // iterate through clickable objects and check each
          for (const obj of repeat_instr_mouse.clickableObjects) {
              if (obj.contains(repeat_instr_mouse)) {
                  gotValidClick = true;
                  repeat_instr_mouse.clicked_name.push(obj.name);
              }
          }
          if (!gotValidClick) {
              repeat_instr_mouse.clicked_name.push(null);
          }
          _mouseXYs = repeat_instr_mouse.getPos();
          repeat_instr_mouse.x.push(_mouseXYs[0]);
          repeat_instr_mouse.y.push(_mouseXYs[1]);
          repeat_instr_mouse.leftButton.push(_mouseButtons[0]);
          repeat_instr_mouse.midButton.push(_mouseButtons[1]);
          repeat_instr_mouse.rightButton.push(_mouseButtons[2]);
          repeat_instr_mouse.time.push(repeat_instr_mouse.mouseClock.getTime());
          if (gotValidClick === true) { // end routine on response
            continueRoutine = false;
          }
        }
      }
    }
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    repeat_instructionComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function repeat_instructionRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'repeat_instruction' ---
    repeat_instructionComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    psychoJS.experiment.addData('repeat_instruction.stopped', globalClock.getTime());
    // store data for psychoJS.experiment (ExperimentHandler)
    psychoJS.experiment.addData('repeat_instr_mouse.x', repeat_instr_mouse.x);
    psychoJS.experiment.addData('repeat_instr_mouse.y', repeat_instr_mouse.y);
    psychoJS.experiment.addData('repeat_instr_mouse.leftButton', repeat_instr_mouse.leftButton);
    psychoJS.experiment.addData('repeat_instr_mouse.midButton', repeat_instr_mouse.midButton);
    psychoJS.experiment.addData('repeat_instr_mouse.rightButton', repeat_instr_mouse.rightButton);
    psychoJS.experiment.addData('repeat_instr_mouse.time', repeat_instr_mouse.time);
    psychoJS.experiment.addData('repeat_instr_mouse.clicked_name', repeat_instr_mouse.clicked_name);
    
    // the Routine "repeat_instruction" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var pre_startMaxDurationReached;
var pre_startMaxDuration;
var pre_startComponents;
function pre_startRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'pre_start' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    pre_startClock.reset(routineTimer.getTime());
    routineTimer.add(2.500000);
    pre_startMaxDurationReached = false;
    // update component parameters for each repeat
    psychoJS.experiment.addData('pre_start.started', globalClock.getTime());
    pre_startMaxDuration = null
    // keep track of which components have finished
    pre_startComponents = [];
    pre_startComponents.push(pre_start_text);
    
    pre_startComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function pre_startRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'pre_start' ---
    // get current time
    t = pre_startClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *pre_start_text* updates
    if (t >= 0.0 && pre_start_text.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      pre_start_text.tStart = t;  // (not accounting for frame time here)
      pre_start_text.frameNStart = frameN;  // exact frame index
      
      pre_start_text.setAutoDraw(true);
    }
    
    
    // if pre_start_text is active this frame...
    if (pre_start_text.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 2.5 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (pre_start_text.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      pre_start_text.tStop = t;  // not accounting for scr refresh
      pre_start_text.frameNStop = frameN;  // exact frame index
      // update status
      pre_start_text.status = PsychoJS.Status.FINISHED;
      pre_start_text.setAutoDraw(false);
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    pre_startComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine && routineTimer.getTime() > 0) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function pre_startRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'pre_start' ---
    pre_startComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    psychoJS.experiment.addData('pre_start.stopped', globalClock.getTime());
    if (routineForceEnded) {
        routineTimer.reset();} else if (pre_startMaxDurationReached) {
        pre_startClock.add(pre_startMaxDuration);
    } else {
        pre_startClock.add(2.500000);
    }
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var SAMMaxDurationReached;
var SAMMaxDuration;
var SAMComponents;
function SAMRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'SAM' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    SAMClock.reset();
    routineTimer.reset();
    SAMMaxDurationReached = false;
    // update component parameters for each repeat
    slider_valence_2.reset()
    slider_arousal.reset()
    // setup some python lists for storing info about the SAM_mouse
    // current position of the mouse:
    SAM_mouse.x = [];
    SAM_mouse.y = [];
    SAM_mouse.leftButton = [];
    SAM_mouse.midButton = [];
    SAM_mouse.rightButton = [];
    SAM_mouse.time = [];
    SAM_mouse.clicked_name = [];
    gotValidClick = false; // until a click is received
    psychoJS.experiment.addData('SAM.started', globalClock.getTime());
    SAMMaxDuration = null
    // keep track of which components have finished
    SAMComponents = [];
    SAMComponents.push(text_1_SAM_practice);
    SAMComponents.push(ValenceImg_practice);
    SAMComponents.push(text_valence_practice);
    SAMComponents.push(slider_valence_2);
    SAMComponents.push(text_arousal_practice);
    SAMComponents.push(slider_arousal);
    SAMComponents.push(SAM_mouse);
    SAMComponents.push(text_continue_practice);
    SAMComponents.push(arousal_image_practice);
    
    SAMComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function SAMRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'SAM' ---
    // get current time
    t = SAMClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *text_1_SAM_practice* updates
    if (t >= 0.0 && text_1_SAM_practice.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      text_1_SAM_practice.tStart = t;  // (not accounting for frame time here)
      text_1_SAM_practice.frameNStart = frameN;  // exact frame index
      
      text_1_SAM_practice.setAutoDraw(true);
    }
    
    
    // if text_1_SAM_practice is active this frame...
    if (text_1_SAM_practice.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *ValenceImg_practice* updates
    if (t >= 0.0 && ValenceImg_practice.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      ValenceImg_practice.tStart = t;  // (not accounting for frame time here)
      ValenceImg_practice.frameNStart = frameN;  // exact frame index
      
      ValenceImg_practice.setAutoDraw(true);
    }
    
    
    // if ValenceImg_practice is active this frame...
    if (ValenceImg_practice.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *text_valence_practice* updates
    if (t >= 0.0 && text_valence_practice.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      text_valence_practice.tStart = t;  // (not accounting for frame time here)
      text_valence_practice.frameNStart = frameN;  // exact frame index
      
      text_valence_practice.setAutoDraw(true);
    }
    
    
    // if text_valence_practice is active this frame...
    if (text_valence_practice.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *slider_valence_2* updates
    if (t >= 0.0 && slider_valence_2.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      slider_valence_2.tStart = t;  // (not accounting for frame time here)
      slider_valence_2.frameNStart = frameN;  // exact frame index
      
      slider_valence_2.setAutoDraw(true);
    }
    
    
    // if slider_valence_2 is active this frame...
    if (slider_valence_2.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *text_arousal_practice* updates
    if (t >= 0.0 && text_arousal_practice.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      text_arousal_practice.tStart = t;  // (not accounting for frame time here)
      text_arousal_practice.frameNStart = frameN;  // exact frame index
      
      text_arousal_practice.setAutoDraw(true);
    }
    
    
    // if text_arousal_practice is active this frame...
    if (text_arousal_practice.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *slider_arousal* updates
    if (t >= 0.0 && slider_arousal.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      slider_arousal.tStart = t;  // (not accounting for frame time here)
      slider_arousal.frameNStart = frameN;  // exact frame index
      
      slider_arousal.setAutoDraw(true);
    }
    
    
    // if slider_arousal is active this frame...
    if (slider_arousal.status === PsychoJS.Status.STARTED) {
    }
    
    // *SAM_mouse* updates
    if (t >= 0.0 && SAM_mouse.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      SAM_mouse.tStart = t;  // (not accounting for frame time here)
      SAM_mouse.frameNStart = frameN;  // exact frame index
      
      SAM_mouse.status = PsychoJS.Status.STARTED;
      SAM_mouse.mouseClock.reset();
      prevButtonState = SAM_mouse.getPressed();  // if button is down already this ISN'T a new click
    }
    
    // if SAM_mouse is active this frame...
    if (SAM_mouse.status === PsychoJS.Status.STARTED) {
      _mouseButtons = SAM_mouse.getPressed();
      if (!_mouseButtons.every( (e,i,) => (e == prevButtonState[i]) )) { // button state changed?
        prevButtonState = _mouseButtons;
        if (_mouseButtons.reduce( (e, acc) => (e+acc) ) > 0) { // state changed to a new click
          // check if the mouse was inside our 'clickable' objects
          gotValidClick = false;
          SAM_mouse.clickableObjects = eval(text_continue_practice)
          ;// make sure the mouse's clickable objects are an array
          if (!Array.isArray(SAM_mouse.clickableObjects)) {
              SAM_mouse.clickableObjects = [SAM_mouse.clickableObjects];
          }
          // iterate through clickable objects and check each
          for (const obj of SAM_mouse.clickableObjects) {
              if (obj.contains(SAM_mouse)) {
                  gotValidClick = true;
                  SAM_mouse.clicked_name.push(obj.name);
              }
          }
          if (!gotValidClick) {
              SAM_mouse.clicked_name.push(null);
          }
          _mouseXYs = SAM_mouse.getPos();
          SAM_mouse.x.push(_mouseXYs[0]);
          SAM_mouse.y.push(_mouseXYs[1]);
          SAM_mouse.leftButton.push(_mouseButtons[0]);
          SAM_mouse.midButton.push(_mouseButtons[1]);
          SAM_mouse.rightButton.push(_mouseButtons[2]);
          SAM_mouse.time.push(SAM_mouse.mouseClock.getTime());
        }
      }
    }
    
    // *text_continue_practice* updates
    if (t >= 0.0 && text_continue_practice.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      text_continue_practice.tStart = t;  // (not accounting for frame time here)
      text_continue_practice.frameNStart = frameN;  // exact frame index
      
      text_continue_practice.setAutoDraw(true);
    }
    
    
    // if text_continue_practice is active this frame...
    if (text_continue_practice.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *arousal_image_practice* updates
    if (t >= 0.0 && arousal_image_practice.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      arousal_image_practice.tStart = t;  // (not accounting for frame time here)
      arousal_image_practice.frameNStart = frameN;  // exact frame index
      
      arousal_image_practice.setAutoDraw(true);
    }
    
    
    // if arousal_image_practice is active this frame...
    if (arousal_image_practice.status === PsychoJS.Status.STARTED) {
    }
    
    // Run 'Each Frame' code from code_10
    if ((((responded_slider_valence && responded_mouse_valence) && responded_slider_arousal) && responded_mouse_arousal)) {
        continueRoutine = false;
    }
    if ((slider_valence_2.getRating() && (! responded_slider_valence))) {
        responded_slider_valence = true;
    }
    if ((gotValidClick && (! responded_mouse_valence))) {
        responded_mouse_valence = true;
    }
    if ((slider_arousal.getRating() && (! responded_slider_arousal))) {
        responded_slider_arousal = true;
    }
    if ((gotValidClick && (! responded_mouse_arousal))) {
        responded_mouse_arousal = true;
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    SAMComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function SAMRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'SAM' ---
    SAMComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    psychoJS.experiment.addData('SAM.stopped', globalClock.getTime());
    psychoJS.experiment.addData('slider_valence_2.response', slider_valence_2.getRating());
    psychoJS.experiment.addData('slider_valence_2.rt', slider_valence_2.getRT());
    psychoJS.experiment.addData('slider_arousal.response', slider_arousal.getRating());
    psychoJS.experiment.addData('slider_arousal.rt', slider_arousal.getRT());
    // store data for psychoJS.experiment (ExperimentHandler)
    psychoJS.experiment.addData('SAM_mouse.x', SAM_mouse.x);
    psychoJS.experiment.addData('SAM_mouse.y', SAM_mouse.y);
    psychoJS.experiment.addData('SAM_mouse.leftButton', SAM_mouse.leftButton);
    psychoJS.experiment.addData('SAM_mouse.midButton', SAM_mouse.midButton);
    psychoJS.experiment.addData('SAM_mouse.rightButton', SAM_mouse.rightButton);
    psychoJS.experiment.addData('SAM_mouse.time', SAM_mouse.time);
    psychoJS.experiment.addData('SAM_mouse.clicked_name', SAM_mouse.clicked_name);
    
    // Run 'End Routine' code from code_10
    responded_slider_valence = false;
    responded_mouse_valence = false;
    responded_slider_arousal = false;
    responded_mouse_arousal = false;
    
    // the Routine "SAM" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var Cont_or_breakMaxDurationReached;
var Cont_or_breakMaxDuration;
var Cont_or_breakComponents;
function Cont_or_breakRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'Cont_or_break' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    Cont_or_breakClock.reset();
    routineTimer.reset();
    Cont_or_breakMaxDurationReached = false;
    // update component parameters for each repeat
    // setup some python lists for storing info about the Instr_cont_break_click
    // current position of the mouse:
    Instr_cont_break_click.x = [];
    Instr_cont_break_click.y = [];
    Instr_cont_break_click.leftButton = [];
    Instr_cont_break_click.midButton = [];
    Instr_cont_break_click.rightButton = [];
    Instr_cont_break_click.time = [];
    Instr_cont_break_click.clicked_name = [];
    gotValidClick = false; // until a click is received
    psychoJS.experiment.addData('Cont_or_break.started', globalClock.getTime());
    Cont_or_breakMaxDuration = null
    // keep track of which components have finished
    Cont_or_breakComponents = [];
    Cont_or_breakComponents.push(Instr_cont_break);
    Cont_or_breakComponents.push(Instr_cont_break_click);
    
    Cont_or_breakComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function Cont_or_breakRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'Cont_or_break' ---
    // get current time
    t = Cont_or_breakClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *Instr_cont_break* updates
    if (t >= 0.0 && Instr_cont_break.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      Instr_cont_break.tStart = t;  // (not accounting for frame time here)
      Instr_cont_break.frameNStart = frameN;  // exact frame index
      
      Instr_cont_break.setAutoDraw(true);
    }
    
    
    // if Instr_cont_break is active this frame...
    if (Instr_cont_break.status === PsychoJS.Status.STARTED) {
    }
    
    // *Instr_cont_break_click* updates
    if (t >= 0.0 && Instr_cont_break_click.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      Instr_cont_break_click.tStart = t;  // (not accounting for frame time here)
      Instr_cont_break_click.frameNStart = frameN;  // exact frame index
      
      Instr_cont_break_click.status = PsychoJS.Status.STARTED;
      Instr_cont_break_click.mouseClock.reset();
      prevButtonState = Instr_cont_break_click.getPressed();  // if button is down already this ISN'T a new click
    }
    
    // if Instr_cont_break_click is active this frame...
    if (Instr_cont_break_click.status === PsychoJS.Status.STARTED) {
      _mouseButtons = Instr_cont_break_click.getPressed();
      if (!_mouseButtons.every( (e,i,) => (e == prevButtonState[i]) )) { // button state changed?
        prevButtonState = _mouseButtons;
        if (_mouseButtons.reduce( (e, acc) => (e+acc) ) > 0) { // state changed to a new click
          // check if the mouse was inside our 'clickable' objects
          gotValidClick = false;
          Instr_cont_break_click.clickableObjects = eval(Instr_cont_break)
          ;// make sure the mouse's clickable objects are an array
          if (!Array.isArray(Instr_cont_break_click.clickableObjects)) {
              Instr_cont_break_click.clickableObjects = [Instr_cont_break_click.clickableObjects];
          }
          // iterate through clickable objects and check each
          for (const obj of Instr_cont_break_click.clickableObjects) {
              if (obj.contains(Instr_cont_break_click)) {
                  gotValidClick = true;
                  Instr_cont_break_click.clicked_name.push(obj.name);
              }
          }
          if (!gotValidClick) {
              Instr_cont_break_click.clicked_name.push(null);
          }
          _mouseXYs = Instr_cont_break_click.getPos();
          Instr_cont_break_click.x.push(_mouseXYs[0]);
          Instr_cont_break_click.y.push(_mouseXYs[1]);
          Instr_cont_break_click.leftButton.push(_mouseButtons[0]);
          Instr_cont_break_click.midButton.push(_mouseButtons[1]);
          Instr_cont_break_click.rightButton.push(_mouseButtons[2]);
          Instr_cont_break_click.time.push(Instr_cont_break_click.mouseClock.getTime());
          if (gotValidClick === true) { // end routine on response
            continueRoutine = false;
          }
        }
      }
    }
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    Cont_or_breakComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function Cont_or_breakRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'Cont_or_break' ---
    Cont_or_breakComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    psychoJS.experiment.addData('Cont_or_break.stopped', globalClock.getTime());
    // store data for psychoJS.experiment (ExperimentHandler)
    psychoJS.experiment.addData('Instr_cont_break_click.x', Instr_cont_break_click.x);
    psychoJS.experiment.addData('Instr_cont_break_click.y', Instr_cont_break_click.y);
    psychoJS.experiment.addData('Instr_cont_break_click.leftButton', Instr_cont_break_click.leftButton);
    psychoJS.experiment.addData('Instr_cont_break_click.midButton', Instr_cont_break_click.midButton);
    psychoJS.experiment.addData('Instr_cont_break_click.rightButton', Instr_cont_break_click.rightButton);
    psychoJS.experiment.addData('Instr_cont_break_click.time', Instr_cont_break_click.time);
    psychoJS.experiment.addData('Instr_cont_break_click.clicked_name', Instr_cont_break_click.clicked_name);
    
    // Run 'End Routine' code from reset_trial_n
    trialNumber = 0;
    
    // the Routine "Cont_or_break" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var Motivation_questMaxDurationReached;
var Motivation_questMaxDuration;
var Motivation_questComponents;
function Motivation_questRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'Motivation_quest' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    Motivation_questClock.reset();
    routineTimer.reset();
    Motivation_questMaxDurationReached = false;
    // update component parameters for each repeat
    slider.reset()
    // setup some python lists for storing info about the mouse_3
    // current position of the mouse:
    mouse_3.x = [];
    mouse_3.y = [];
    mouse_3.leftButton = [];
    mouse_3.midButton = [];
    mouse_3.rightButton = [];
    mouse_3.time = [];
    mouse_3.clicked_name = [];
    gotValidClick = false; // until a click is received
    psychoJS.experiment.addData('Motivation_quest.started', globalClock.getTime());
    Motivation_questMaxDuration = null
    // keep track of which components have finished
    Motivation_questComponents = [];
    Motivation_questComponents.push(Mot_q);
    Motivation_questComponents.push(slider);
    Motivation_questComponents.push(PleaseclickHERE);
    Motivation_questComponents.push(mouse_3);
    
    Motivation_questComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function Motivation_questRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'Motivation_quest' ---
    // get current time
    t = Motivation_questClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *Mot_q* updates
    if (t >= 0.0 && Mot_q.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      Mot_q.tStart = t;  // (not accounting for frame time here)
      Mot_q.frameNStart = frameN;  // exact frame index
      
      Mot_q.setAutoDraw(true);
    }
    
    
    // if Mot_q is active this frame...
    if (Mot_q.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *slider* updates
    if (t >= 0.0 && slider.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      slider.tStart = t;  // (not accounting for frame time here)
      slider.frameNStart = frameN;  // exact frame index
      
      slider.setAutoDraw(true);
    }
    
    
    // if slider is active this frame...
    if (slider.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *PleaseclickHERE* updates
    if (t >= 0.0 && PleaseclickHERE.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      PleaseclickHERE.tStart = t;  // (not accounting for frame time here)
      PleaseclickHERE.frameNStart = frameN;  // exact frame index
      
      PleaseclickHERE.setAutoDraw(true);
    }
    
    
    // if PleaseclickHERE is active this frame...
    if (PleaseclickHERE.status === PsychoJS.Status.STARTED) {
    }
    
    // *mouse_3* updates
    if (t >= 0.0 && mouse_3.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      mouse_3.tStart = t;  // (not accounting for frame time here)
      mouse_3.frameNStart = frameN;  // exact frame index
      
      mouse_3.status = PsychoJS.Status.STARTED;
      mouse_3.mouseClock.reset();
      prevButtonState = mouse_3.getPressed();  // if button is down already this ISN'T a new click
    }
    
    // if mouse_3 is active this frame...
    if (mouse_3.status === PsychoJS.Status.STARTED) {
      _mouseButtons = mouse_3.getPressed();
      if (!_mouseButtons.every( (e,i,) => (e == prevButtonState[i]) )) { // button state changed?
        prevButtonState = _mouseButtons;
        if (_mouseButtons.reduce( (e, acc) => (e+acc) ) > 0) { // state changed to a new click
          // check if the mouse was inside our 'clickable' objects
          gotValidClick = false;
          mouse_3.clickableObjects = eval(PleaseclickHERE)
          ;// make sure the mouse's clickable objects are an array
          if (!Array.isArray(mouse_3.clickableObjects)) {
              mouse_3.clickableObjects = [mouse_3.clickableObjects];
          }
          // iterate through clickable objects and check each
          for (const obj of mouse_3.clickableObjects) {
              if (obj.contains(mouse_3)) {
                  gotValidClick = true;
                  mouse_3.clicked_name.push(obj.name);
              }
          }
          if (!gotValidClick) {
              mouse_3.clicked_name.push(null);
          }
          _mouseXYs = mouse_3.getPos();
          mouse_3.x.push(_mouseXYs[0]);
          mouse_3.y.push(_mouseXYs[1]);
          mouse_3.leftButton.push(_mouseButtons[0]);
          mouse_3.midButton.push(_mouseButtons[1]);
          mouse_3.rightButton.push(_mouseButtons[2]);
          mouse_3.time.push(mouse_3.mouseClock.getTime());
          if (gotValidClick === true) { // end routine on response
            continueRoutine = false;
          }
        }
      }
    }
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    Motivation_questComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function Motivation_questRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'Motivation_quest' ---
    Motivation_questComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    psychoJS.experiment.addData('Motivation_quest.stopped', globalClock.getTime());
    psychoJS.experiment.addData('slider.response', slider.getRating());
    psychoJS.experiment.addData('slider.rt', slider.getRT());
    // store data for psychoJS.experiment (ExperimentHandler)
    psychoJS.experiment.addData('mouse_3.x', mouse_3.x);
    psychoJS.experiment.addData('mouse_3.y', mouse_3.y);
    psychoJS.experiment.addData('mouse_3.leftButton', mouse_3.leftButton);
    psychoJS.experiment.addData('mouse_3.midButton', mouse_3.midButton);
    psychoJS.experiment.addData('mouse_3.rightButton', mouse_3.rightButton);
    psychoJS.experiment.addData('mouse_3.time', mouse_3.time);
    psychoJS.experiment.addData('mouse_3.clicked_name', mouse_3.clicked_name);
    
    // the Routine "Motivation_quest" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var thanks_3MaxDurationReached;
var thanks_3MaxDuration;
var thanks_3Components;
function thanks_3RoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'thanks_3' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    thanks_3Clock.reset();
    routineTimer.reset();
    thanks_3MaxDurationReached = false;
    // update component parameters for each repeat
    // setup some python lists for storing info about the mouse_thanks
    // current position of the mouse:
    mouse_thanks.x = [];
    mouse_thanks.y = [];
    mouse_thanks.leftButton = [];
    mouse_thanks.midButton = [];
    mouse_thanks.rightButton = [];
    mouse_thanks.time = [];
    mouse_thanks.clicked_name = [];
    gotValidClick = false; // until a click is received
    psychoJS.experiment.addData('thanks_3.started', globalClock.getTime());
    thanks_3MaxDuration = null
    // keep track of which components have finished
    thanks_3Components = [];
    thanks_3Components.push(thank_you);
    thanks_3Components.push(mouse_thanks);
    
    thanks_3Components.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function thanks_3RoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'thanks_3' ---
    // get current time
    t = thanks_3Clock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *thank_you* updates
    if (t >= 0.0 && thank_you.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      thank_you.tStart = t;  // (not accounting for frame time here)
      thank_you.frameNStart = frameN;  // exact frame index
      
      thank_you.setAutoDraw(true);
    }
    
    
    // if thank_you is active this frame...
    if (thank_you.status === PsychoJS.Status.STARTED) {
    }
    
    // *mouse_thanks* updates
    if (t >= 0.0 && mouse_thanks.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      mouse_thanks.tStart = t;  // (not accounting for frame time here)
      mouse_thanks.frameNStart = frameN;  // exact frame index
      
      mouse_thanks.status = PsychoJS.Status.STARTED;
      mouse_thanks.mouseClock.reset();
      prevButtonState = mouse_thanks.getPressed();  // if button is down already this ISN'T a new click
    }
    
    // if mouse_thanks is active this frame...
    if (mouse_thanks.status === PsychoJS.Status.STARTED) {
      _mouseButtons = mouse_thanks.getPressed();
      if (!_mouseButtons.every( (e,i,) => (e == prevButtonState[i]) )) { // button state changed?
        prevButtonState = _mouseButtons;
        if (_mouseButtons.reduce( (e, acc) => (e+acc) ) > 0) { // state changed to a new click
          // check if the mouse was inside our 'clickable' objects
          gotValidClick = false;
          mouse_thanks.clickableObjects = eval(thank_you)
          ;// make sure the mouse's clickable objects are an array
          if (!Array.isArray(mouse_thanks.clickableObjects)) {
              mouse_thanks.clickableObjects = [mouse_thanks.clickableObjects];
          }
          // iterate through clickable objects and check each
          for (const obj of mouse_thanks.clickableObjects) {
              if (obj.contains(mouse_thanks)) {
                  gotValidClick = true;
                  mouse_thanks.clicked_name.push(obj.name);
              }
          }
          if (!gotValidClick) {
              mouse_thanks.clicked_name.push(null);
          }
          _mouseXYs = mouse_thanks.getPos();
          mouse_thanks.x.push(_mouseXYs[0]);
          mouse_thanks.y.push(_mouseXYs[1]);
          mouse_thanks.leftButton.push(_mouseButtons[0]);
          mouse_thanks.midButton.push(_mouseButtons[1]);
          mouse_thanks.rightButton.push(_mouseButtons[2]);
          mouse_thanks.time.push(mouse_thanks.mouseClock.getTime());
          if (gotValidClick === true) { // end routine on response
            continueRoutine = false;
          }
        }
      }
    }
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    thanks_3Components.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function thanks_3RoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'thanks_3' ---
    thanks_3Components.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    psychoJS.experiment.addData('thanks_3.stopped', globalClock.getTime());
    // store data for psychoJS.experiment (ExperimentHandler)
    psychoJS.experiment.addData('mouse_thanks.x', mouse_thanks.x);
    psychoJS.experiment.addData('mouse_thanks.y', mouse_thanks.y);
    psychoJS.experiment.addData('mouse_thanks.leftButton', mouse_thanks.leftButton);
    psychoJS.experiment.addData('mouse_thanks.midButton', mouse_thanks.midButton);
    psychoJS.experiment.addData('mouse_thanks.rightButton', mouse_thanks.rightButton);
    psychoJS.experiment.addData('mouse_thanks.time', mouse_thanks.time);
    psychoJS.experiment.addData('mouse_thanks.clicked_name', mouse_thanks.clicked_name);
    
    // the Routine "thanks_3" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var end_routineMaxDurationReached;
var end_routineMaxDuration;
var end_routineComponents;
function end_routineRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'end_routine' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    end_routineClock.reset();
    routineTimer.reset();
    end_routineMaxDurationReached = false;
    // update component parameters for each repeat
    // setup some python lists for storing info about the end_message_click
    // current position of the mouse:
    end_message_click.x = [];
    end_message_click.y = [];
    end_message_click.leftButton = [];
    end_message_click.midButton = [];
    end_message_click.rightButton = [];
    end_message_click.time = [];
    end_message_click.clicked_name = [];
    gotValidClick = false; // until a click is received
    psychoJS.experiment.addData('end_routine.started', globalClock.getTime());
    end_routineMaxDuration = null
    // keep track of which components have finished
    end_routineComponents = [];
    end_routineComponents.push(end_message);
    end_routineComponents.push(end_message_click);
    
    end_routineComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function end_routineRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'end_routine' ---
    // get current time
    t = end_routineClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *end_message* updates
    if (t >= 0.0 && end_message.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      end_message.tStart = t;  // (not accounting for frame time here)
      end_message.frameNStart = frameN;  // exact frame index
      
      end_message.setAutoDraw(true);
    }
    
    
    // if end_message is active this frame...
    if (end_message.status === PsychoJS.Status.STARTED) {
    }
    
    // *end_message_click* updates
    if (t >= 0.0 && end_message_click.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      end_message_click.tStart = t;  // (not accounting for frame time here)
      end_message_click.frameNStart = frameN;  // exact frame index
      
      end_message_click.status = PsychoJS.Status.STARTED;
      end_message_click.mouseClock.reset();
      prevButtonState = end_message_click.getPressed();  // if button is down already this ISN'T a new click
    }
    
    // if end_message_click is active this frame...
    if (end_message_click.status === PsychoJS.Status.STARTED) {
      _mouseButtons = end_message_click.getPressed();
      if (!_mouseButtons.every( (e,i,) => (e == prevButtonState[i]) )) { // button state changed?
        prevButtonState = _mouseButtons;
        if (_mouseButtons.reduce( (e, acc) => (e+acc) ) > 0) { // state changed to a new click
          // check if the mouse was inside our 'clickable' objects
          gotValidClick = false;
          end_message_click.clickableObjects = eval(end_message)
          ;// make sure the mouse's clickable objects are an array
          if (!Array.isArray(end_message_click.clickableObjects)) {
              end_message_click.clickableObjects = [end_message_click.clickableObjects];
          }
          // iterate through clickable objects and check each
          for (const obj of end_message_click.clickableObjects) {
              if (obj.contains(end_message_click)) {
                  gotValidClick = true;
                  end_message_click.clicked_name.push(obj.name);
              }
          }
          if (!gotValidClick) {
              end_message_click.clicked_name.push(null);
          }
          _mouseXYs = end_message_click.getPos();
          end_message_click.x.push(_mouseXYs[0]);
          end_message_click.y.push(_mouseXYs[1]);
          end_message_click.leftButton.push(_mouseButtons[0]);
          end_message_click.midButton.push(_mouseButtons[1]);
          end_message_click.rightButton.push(_mouseButtons[2]);
          end_message_click.time.push(end_message_click.mouseClock.getTime());
          // end routine on response
          continueRoutine = false;
        }
      }
    }
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    end_routineComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function end_routineRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'end_routine' ---
    end_routineComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    psychoJS.experiment.addData('end_routine.stopped', globalClock.getTime());
    // store data for psychoJS.experiment (ExperimentHandler)
    psychoJS.experiment.addData('end_message_click.x', end_message_click.x);
    psychoJS.experiment.addData('end_message_click.y', end_message_click.y);
    psychoJS.experiment.addData('end_message_click.leftButton', end_message_click.leftButton);
    psychoJS.experiment.addData('end_message_click.midButton', end_message_click.midButton);
    psychoJS.experiment.addData('end_message_click.rightButton', end_message_click.rightButton);
    psychoJS.experiment.addData('end_message_click.time', end_message_click.time);
    psychoJS.experiment.addData('end_message_click.clicked_name', end_message_click.clicked_name);
    
    // the Routine "end_routine" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


function importConditions(currentLoop) {
  return async function () {
    psychoJS.importAttributes(currentLoop.getCurrentTrial());
    return Scheduler.Event.NEXT;
    };
}


async function quitPsychoJS(message, isCompleted) {
  // Check for and save orphaned data
  if (psychoJS.experiment.isEntryEmpty()) {
    psychoJS.experiment.nextEntry();
  }
  psychoJS.window.close();
  psychoJS.quit({message: message, isCompleted: isCompleted});
  
  return Scheduler.Event.QUIT;
}
