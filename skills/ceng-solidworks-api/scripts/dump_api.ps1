# Regenerates the authoritative data in references/verified-api.md by reflecting over the
# SolidWorks interop assemblies actually installed on this machine.
#
#   powershell -File dump_api.ps1               # enums + signatures to stdout
#   powershell -File dump_api.ps1 -Enum swSelectType_e
#   powershell -File dump_api.ps1 -Iface IDrawingDoc -Method Create
#
# Run this instead of trusting any prose reference (including verified-api.md) whenever a
# constant value or a parameter count actually matters.

param(
  [string]$Enum   = "",
  [string]$Iface  = "",
  [string]$Method = "",
  [string]$Base   = "C:\Program Files\SOLIDWORKS Corp\SOLIDWORKS"
)

$ErrorActionPreference = "Stop"

$constAsm = [Reflection.Assembly]::LoadFrom("$Base\SolidWorks.Interop.swconst.dll")
$swAsm    = [Reflection.Assembly]::LoadFrom("$Base\SolidWorks.Interop.sldworks.dll")
Write-Output "swconst  $($constAsm.GetName().Version)"
Write-Output "sldworks $($swAsm.GetName().Version)"

function Dump-Enum($pattern) {
  $types = $constAsm.GetTypes() | Where-Object { $_.IsEnum -and $_.Name -match $pattern }
  if (-not $types) { Write-Output "no enum matching '$pattern'"; return }
  foreach ($t in $types) {
    Write-Output "`n### $($t.Name)"
    foreach ($n in [Enum]::GetNames($t)) {
      Write-Output ("{0} = {1}" -f $n, [int]([Enum]::Parse($t, $n)))
    }
  }
}

function Dump-Iface($ifacePattern, $methodPattern) {
  $types = $swAsm.GetTypes() | Where-Object { $_.Name -match $ifacePattern }
  if (-not $types) { Write-Output "no interface matching '$ifacePattern'"; return }
  foreach ($t in $types) {
    $ms = $t.GetMethods() | Where-Object { $_.Name -match $methodPattern } | Sort-Object Name
    if (-not $ms) { continue }
    Write-Output "`n### $($t.Name)"
    foreach ($m in $ms) {
      $ps = $m.GetParameters() | ForEach-Object {
        $tn = $_.ParameterType.Name -replace '&$','' `
              -replace '^Int32$','int' -replace '^Double$','double' `
              -replace '^Boolean$','bool' -replace '^String$','string' `
              -replace '^Object$','object' -replace '^Int16$','short'
        "$tn $($_.Name)"
      }
      $rt = $m.ReturnType.Name -replace '^Int32$','int' -replace '^Double$','double' `
            -replace '^Boolean$','bool' -replace '^String$','string' `
            -replace '^Object$','object' -replace '^Void$','void'
      Write-Output ("  {0}({1}) -> {2}" -f $m.Name, ($ps -join ', '), $rt)
    }
  }
}

if ($Enum)  { Dump-Enum $Enum; exit }
if ($Iface) { Dump-Iface $Iface $(if ($Method) { $Method } else { "." }); exit }

# Default sweep: the enums and interfaces that verified-api.md documents.
Dump-Enum '^(swEndConditions_e|swStartConditions_e|swSelectType_e|swDocumentTypes_e|swStandardViews_e|swChamferType_e|swAnnotationType_e|swDimensionType_e|swInsertAnnotation_e|swImportModelItemsSource_e|swViewDisplayMode_e|swDwgPaperSizes_e|swDeleteSelectionOptions_e)$'
Dump-Iface '^ISketchManager$'  '^(CreateCircle|CreateCircleByRadius|CreateArc|Create3PointArc|CreateLine|CreateCenterLine|CreateCornerRectangle|CreateCenterRectangle|CreateEllipse|CreateSpline|CreatePolygon|CreateSketchSlot|InsertSketch|SketchUseEdge3)$'
Dump-Iface '^IFeatureManager$' '^(FeatureExtrusion3|FeatureExtrusion2|FeatureCut4|FeatureCut3|FeatureRevolve2|FeatureFillet3|InsertFeatureChamfer|FeatureCircularPattern4|FeatureLinearPattern4|InsertMirrorFeature2)$'
Dump-Iface '^IDrawingDoc$'     '^(NewSheet4|SetupSheet5|CreateDrawViewFromModelView3|CreateSectionViewAt5|CreateDetailViewAt4|InsertModelAnnotations3|InsertModelDimensions|ActivateView)$'
Dump-Iface '^(IView|IAnnotation|IDisplayDimension)$' '^(GetName2|GetOutline|Position|SetPosition|GetPosition|GetType|Select3|GetDisplayData|GetDimension|GetAnnotation)$'
Dump-Iface '^IModelDoc2$'      '^(InsertSketch2|SaveAs3|InsertFeatureShell|InsertFeatureShellAddThickness|EditRebuild3|ForceRebuild3|ClearSelection2)$'
Dump-Iface '^ISldWorks$'       '^(NewPart|NewDocument|OpenDoc6|CloseAllDocuments)$'
Dump-Iface '^IFeatureManager$' '^(InsertRefPlane|InsertMirrorFeature2)$'
