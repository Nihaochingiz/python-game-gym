import {Compartment, EditorState} from "@codemirror/state";
import {EditorView, highlightActiveLine, highlightActiveLineGutter, keymap, lineNumbers} from "@codemirror/view";
import {defaultKeymap, history, historyKeymap, indentWithTab} from "@codemirror/commands";
import {autocompletion, completionKeymap} from "@codemirror/autocomplete";
import {bracketMatching, HighlightStyle, indentOnInput, indentUnit, syntaxHighlighting} from "@codemirror/language";
import {python} from "@codemirror/lang-python";
import {tags} from "@lezer/highlight";

const colors = HighlightStyle.define([
  {tag: [tags.keyword, tags.operatorKeyword], color: "#7336a1", fontWeight: "600"},
  {tag: [tags.string, tags.special(tags.string)], color: "#12634d"},
  {tag: [tags.number, tags.bool, tags.null], color: "#9b4620"},
  {tag: tags.comment, color: "#5b687e", fontStyle: "italic"},
  {tag: tags.definition(tags.variableName), color: "#2845a0"},
  {tag: tags.typeName, color: "#3054a1"},
  {tag: [tags.meta, tags.processingInstruction], color: "#8a4562"},
]);

export function createEditor(parent, {onChange, onRun}) {
  const permissions = new Compartment();
  let disabled = true;
  const access = () => [EditorState.readOnly.of(disabled), EditorView.editable.of(!disabled)];
  const extensions = [
    EditorView.cspNonce.of(document.querySelector('meta[name="style-nonce"]').content),
    EditorView.contentAttributes.of({
      "aria-label": "Код решения Python",
      "aria-describedby": "editor-help",
      spellcheck: "false",
      autocapitalize: "off",
      autocomplete: "off",
    }),
    lineNumbers(), highlightActiveLine(), highlightActiveLineGutter(),
    history(), python(), indentOnInput(), indentUnit.of("    "), EditorState.tabSize.of(4),
    bracketMatching(), syntaxHighlighting(colors),
    autocompletion({tooltipClass: () => "python-completions"}),
    keymap.of([
      {key: "Ctrl-Enter", mac: "Ctrl-Enter", run: () => { onRun(); return true; }},
      {key: "Mod-Enter", run: () => { onRun(); return true; }},
      ...completionKeymap, indentWithTab, ...defaultKeymap, ...historyKeymap,
    ]),
    EditorView.updateListener.of((update) => {
      if (update.docChanged) onChange(update.state.doc.toString());
    }),
  ];
  const view = new EditorView({parent, extensions: [extensions, permissions.of(access())]});

  return {
    getValue: () => view.state.doc.toString(),
    load(source) {
      // Replacing the state keeps undo history and completions scoped to the current task.
      view.setState(EditorState.create({doc: source, extensions: [extensions, permissions.of(access())]}));
      view.scrollDOM.scrollTop = 0;
      view.scrollDOM.scrollLeft = 0;
    },
    replace(source) {
      view.dispatch({changes: {from: 0, to: view.state.doc.length, insert: source}});
    },
    setDisabled(next) {
      if (next === disabled) return;
      disabled = next;
      view.dispatch({effects: permissions.reconfigure(access())});
    },
    focus: () => view.focus(),
  };
}
