param([string]$Action='Read')
Add-Type -AssemblyName UIAutomationClient
Add-Type -AssemblyName UIAutomationTypes
$editor=Get-Process 'World Editor' | Select-Object -First 1
$parent=[System.Windows.Automation.AutomationElement]::RootElement
$match=[System.Windows.Automation.PropertyCondition]::new([System.Windows.Automation.AutomationElement]::ProcessIdProperty,$editor.Id)
$editorElement=[System.Windows.Automation.AutomationElement]::FromHandle($editor.MainWindowHandle); $windows=$editorElement.FindAll([System.Windows.Automation.TreeScope]::Children,[System.Windows.Automation.PropertyCondition]::new([System.Windows.Automation.AutomationElement]::ControlTypeProperty,[System.Windows.Automation.ControlType]::Window))
foreach($w in $windows){
 $caption=$w.Current.Name
 if($caption -match 'Size and Camera Bounds|Map Properties'){
  $all=$w.FindAll([System.Windows.Automation.TreeScope]::Descendants,[System.Windows.Automation.Condition]::TrueCondition)
  if($Action -eq 'Read'){
   $caption
   foreach($c in $all){
    $n=$c.Current.Name;$v=$null
    try{$v=$c.GetCurrentPattern([System.Windows.Automation.ValuePattern]::Pattern).Current.Value}catch{}
    if($n -or $v){"$($c.Current.ControlType.ProgrammaticName) $n $v"}
   }
  }elseif($Action -eq 'Dismiss'){
   $btn=@($all|Where-Object {$_.Current.Name -eq 'Cancel' -and $_.Current.ControlType -eq [System.Windows.Automation.ControlType]::Button})
   if($btn.Count -ne 1){throw 'Expected one Cancel button'}
   $btn[0].GetCurrentPattern([System.Windows.Automation.InvokePattern]::Pattern).Invoke()
  }
 }else{$caption}
}

