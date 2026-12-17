/* Mirror displayed first-column questions in Word without mutating feedback rows. */
(function (root) {
  'use strict';
  const build = root.WalkthroughDocx.build;
  root.WalkthroughDocx.build = function (config, answers) {
    const tasks = config.tasks.map(task => {
      if (task.kind !== 'table') return task;
      const rows = task.rows.map(row => {
        if (!row.display_question || row.cells[0].response) return row;
        const text = [row.display_label || row.label, row.display_question].join('\n\n');
        return {...row, cells: [{...row.cells[0], text}, ...row.cells.slice(1)]};
      });
      return {...task, rows};
    });
    return build({...config, tasks}, answers);
  };
}(globalThis));
